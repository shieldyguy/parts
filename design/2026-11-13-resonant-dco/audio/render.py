#!/usr/bin/env python3
"""Something to listen to: the circuit simulated in ngspice, recorded to WAV.

Every sound here is lp, the voice's output, out of the transistor-level
simulation (sim/play.cir: the same voice as everywhere else). The only
things done to it afterwards are what a recording does: a 20 kHz low-pass,
48 kHz sampling, a 5 Hz high-pass for the DC the output capacitor would
block, and a gain. The low-pass matters: the recording IS a sampler, and
without it the recording would alias even though the instrument does not.

The DAC codes for each note come from the firmware's servo locking that note
(evidence/results/codes.json, made on first use).

    python3 audio/render.py            make every file listed in TRACKS
    python3 audio/render.py 1 3        make only those
"""
import json, math, os, struct, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, os.path.join(ROOT, 'evidence'))
import bench, rdco
from common import pmap, OUT
from req1_sine import nominal_code, Q_ZERO

DECK = os.path.join(ROOT, 'sim', 'play.cir')
FS = 48000
OVER = 32                       # the simulation is first laid on a 1.536 MHz grid
CODES = os.path.join(OUT, 'codes.json')
Q_PER_CODE = -0.0003            # 1/Q per resonance DAC code (evidence/req3_control.py)


# ------------------------------------------------------------ DAC codes

def lock_note(note):
    h = bench.lock(note, nominal_code(rdco.midi_hz(note)), Q_ZERO, iters=12, verbose=False)
    return note, h[-1]['code_f'], h[-1]['code_q'], bool(h[-1]['locked'])


def codes_for(notes):
    """Frequency and resonance codes at which each note is a clean sine, as
    the servo finds them. Kept between runs."""
    have = {}
    if os.path.exists(CODES):
        with open(CODES) as f:
            have = {int(k): v for k, v in json.load(f).items()}
    need = sorted(set(notes) - set(have))
    if need:
        for note, cf, cq, ok in pmap(lock_note, need):
            if not ok:
                raise RuntimeError('servo did not lock note %d' % note)
            have[note] = [cf, cq]
        with open(CODES, 'w') as f:
            json.dump({str(k): v for k, v in sorted(have.items())}, f)
    return have


def code_for_pitch(table, semis):
    """Frequency code for a pitch between the learned notes: straight line
    between the two nearest, as the firmware does."""
    ks = sorted(table)
    a = max([k for k in ks if k <= semis] or [ks[0]])
    b = min([k for k in ks if k > semis] or [ks[-1]])
    if a == b:
        a = ks[-2]
    return table[a][0] + (table[b][0] - table[a][0]) * (semis - a) / (b - a)


# ---------------------------------------------------------- simulation

def pwl(points):
    out, last = [], None
    for t, v in points:
        if last is not None and t <= last:
            t = last + 1e-9
        out.append('%r %r' % (t, v))
        last = t
    return 'PWL(' + ' '.join(out) + ')'


def simulate(resets, widths, cvf, cvq, cvl, tstop, tag):
    """resets: reset times; widths: pulse width of each; cv*: lists of (time,
    volts). Returns time and lp."""
    import re
    wmin = min(widths)
    edge = [5e-9]
    def edit(text):
        pts = []
        e = edge[0]
        for t, w in zip(resets, widths):
            if t <= 0:
                continue                # the deck starts on its reset levels; see rdco.reset_pwl
            pts += ['%r 0' % t, '%r 3.3' % (t + e), '%r 3.3' % (t + e + w), '%r 0' % (t + 2 * e + w)]
        text = re.sub(r'^VRST\s+reset\s+0\s+PULSE\(.*$', 'VRST reset 0 PWL(0 0 ' + ' '.join(pts) + ')',
                      text, count=1, flags=re.M)
        for name, pts in (('VCF dcf', cvf), ('VCQ dcq', cvq), ('VCL dcl', cvl)):
            text = re.sub(r'^%s 0 \{\w+\}$' % name, '%s 0 %s' % (name, pwl(pts)), text, count=1, flags=re.M)
        return text.replace('write play.raw', 'write %s.raw' % tag)
    step = 6 * wmin
    raw = os.path.join(ROOT, 'sim', tag + '.raw')
    for attempt in range(12):
        try:
            rdco.run(DECK, dict(tstop=tstop, tstep=step), edit=edit, timeout=6 * 3600)
            d = rdco.read_raw(raw)
            os.unlink(raw)
            rdco.check_reset_times(d['time'], d['v(reset)'], [r for r in resets if 0 < r < tstop - 5e-6], wmin)
            return d['time'], d['v(lp)']
        except rdco.SkippedReset:
            rdco.SKIPS += 1
            step *= 0.5
        except rdco.Stalled:
            edge[0] *= 1.07         # see rdco.Stalled
            step *= 0.93
    raise RuntimeError('ngspice would not get through this track')


# ----------------------------------------------------------- recording

def lowpass_decimate(x, factor, taps_per=24, beta=12.0):
    """Windowed-sinc low-pass at 0.42 of the new sample rate, then keep one
    sample in `factor`. Kaiser beta 12: stopband 115 dB down."""
    n = taps_per * factor * 2 + 1
    k = np.arange(n) - (n - 1) / 2
    fc = 0.42 / factor
    h = 2 * fc * np.sinc(2 * fc * k) * np.kaiser(n, beta)
    h /= h.sum()
    y = np.convolve(x, h, mode='same')
    return y[::factor]


def record(t, v, t0, t1):
    """lp from t0 to t1 as 48 kHz samples."""
    n = int(round((t1 - t0) * FS * OVER))
    tt = t0 + np.arange(n) / (FS * OVER)
    x = np.interp(tt, t, v) - 1.024
    x = lowpass_decimate(x, 4)
    x = lowpass_decimate(x, 8)
    # the output capacitor: 5 Hz high-pass
    a = math.exp(-2 * math.pi * 5.0 / FS)
    y = np.empty_like(x)
    px, py = x[0], 0.0
    for i in range(len(x)):
        py = a * (py + x[i] - px)
        px = x[i]
        y[i] = py
    return y


def write_wav(path, y, gain):
    y = np.clip(y * gain, -1.0, 1.0)
    data = (y * (2 ** 23 - 1)).astype(np.int32)
    b = bytearray()
    for s in data:
        b += struct.pack('<i', int(s))[:3]
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(3)
        w.setframerate(FS)
        w.writeframes(bytes(b))


# -------------------------------------------------------------- tracks
# A track is a list of segments. Each segment holds, as functions of time
# within the segment or as constants: pitch (MIDI note, may be fractional),
# ratio (resonant frequency / pitch), damp (1/Q), level (V).

def seg(dur, pitch, ratio=1.0, damp=0.0, level=0.8):
    f = lambda x: x if callable(x) else (lambda u, x=x: x)
    return dict(dur=dur, pitch=f(pitch), ratio=f(ratio), damp=f(damp), level=f(level))


def build(track, table, clock=None):
    """Turn a track into reset times and DAC voltages. clock=None: the voice
    timer (whole 170 MHz ticks per period). clock=fs: a phase accumulator
    running at fs, the control for the aliasing comparison."""
    resets, widths, cvf, cvq, cvl = [], [], [], [], []
    t = 0.0
    phase_t = 0.0
    for s in track:
        t_end = t + s['dur']
        while (phase_t if clock else t) < t_end - 1e-12:
            now = phase_t if clock else t
            u = (now - (t_end - s['dur'])) / s['dur']
            pitch = s['pitch'](u)
            fq = rdco.midi_hz(pitch)
            ticks = bench.F_TIM / fq
            psc = max(1, math.ceil(ticks / 65536.0))
            arr = round(ticks / psc)
            period = psc * arr / bench.F_TIM
            width = max(1, round(1e-6 * bench.F_TIM / psc)) * psc / bench.F_TIM
            if clock:
                tr = math.ceil(phase_t * clock - 1e-9) / clock      # next clock edge at or after
                phase_t += 1.0 / fq
                width = 1e-6
            else:
                tr = t
                t += period
            ratio, damp, level = s['ratio'](u), s['damp'](u), s['level'](u)
            if ratio == 1.0 and damp == 0.0 and abs(pitch - round(pitch)) < 1e-9 and int(round(pitch)) in table:
                cf, cq = table[int(round(pitch))]
            else:
                cf = code_for_pitch(table, pitch + 12 * math.log2(ratio))
                near = min(table, key=lambda k: abs(k - pitch))
                cq = table[near][1] + damp / Q_PER_CODE
            cf, cq = int(round(cf)), int(round(max(400, min(3695, cq))))
            cl = int(round((bench.VREF + level) / bench.VREFP * 4096))
            resets.append(tr)
            widths.append(width)
            for lst, code in ((cvf, cf), (cvq, cq), (cvl, cl)):
                v = bench.dac(code)
                if not lst:
                    lst.append((0.0, v))
                elif lst[-1][1] != v:
                    lst.append((tr + 0.2e-6, lst[-1][1]))
                    lst.append((tr + 1.2e-6, v))
        if clock:
            t = t_end
    total = sum(s['dur'] for s in track)
    for lst in (cvf, cvq, cvl):
        lst.append((total + 1e-3, lst[-1][1]))
    return resets, widths, cvf, cvq, cvl, total


def env(attack, hold_level, end_level):
    """A level that rises in `attack` (a fraction of the segment) and then
    falls away to end_level: an envelope made with the reset level alone."""
    return lambda u: hold_level * u / attack if u < attack else hold_level + (end_level - hold_level) * (u - attack) / (1 - attack)


def fade(level=0.8, edge=0.03):
    return lambda u: level * min(1.0, u / edge, (1 - u) / edge)


CHORD = [48, 55, 60, 64, 67, 72, 76, 84]
ARP = [36, 48, 55, 60, 64, 67, 72, 79, 84, 96]

TRACKS = {
    '1': ('1_sine_A4.wav', 'one voice, A4, the plain sine',
          [[seg(1.5, 69, level=fade())]]),
    '2': ('2_notes_and_levels.wav', 'one voice, ten notes over five octaves, each shaped with the reset level alone',
          [[seg(0.32, n, level=env(0.02, 0.8, 0.15)) for n in ARP]]),
    '3': ('3_resonant_sweep.wav', 'A2, the pair ringing from the pitch up to 24 times it and back, 1/Q 0.06',
          [[seg(0.3, 45, level=fade(0.6, 0.1)),
            seg(2.2, 45, ratio=lambda u: 24.0 ** u, damp=0.06, level=0.6),
            seg(2.2, 45, ratio=lambda u: 24.0 ** (1 - u), damp=0.06, level=0.6),
            seg(0.3, 45, level=lambda u: 0.6 * (1 - u))]]),
    '4': ('4_resonance_amount.wav', 'A2 ringing at 7.3 times the pitch while 1/Q goes from 0.5 to 0.01 and back',
          [[seg(2.0, 45, ratio=7.3, damp=lambda u: 0.5 * (0.02 ** u), level=0.6),
            seg(2.0, 45, ratio=7.3, damp=lambda u: 0.5 * (0.02 ** (1 - u)), level=0.6)]]),
    '5': ('5_eight_voices.wav', 'eight voices coming in one at a time (eight single-voice simulations, summed)',
          [[seg(0.25 * k + 0.01, n, level=0.0), seg(3.0 - 0.25 * k - 0.01, n, level=env(0.02, 0.7, 0.45))]
           for k, n in enumerate(CHORD)]),
    '6a': ('6a_glide_timer.wav', 'a bright resonant wave gliding from 1 kHz to 6.6 kHz, resets from the voice timer',
           [[seg(2.5, lambda u: 84 + 32 * u, ratio=2.7, damp=0.05, level=0.6)]]),
    '6b': ('6b_glide_aliased_control.wav', 'CONTROL, not the design: the same glide with resets from a 48 kHz phase accumulator',
           [[seg(2.5, lambda u: 84 + 32 * u, ratio=2.7, damp=0.05, level=0.6)]]),
}


def render_voice(a):
    key, i, track, table = a
    clock = 48000.0 if key == '6b' else None
    resets, widths, cvf, cvq, cvl, total = build(track, table, clock)
    t, v = simulate(resets, widths, cvf, cvq, cvl, total, 'play_%s_%d' % (key, i))
    return record(t, v, 0.0, total)


def main():
    keys = sys.argv[1:] or list(TRACKS)
    notes = set(range(24, 121, 6)) | set(CHORD) | set(ARP) | {45, 69}
    table = codes_for(notes)
    table = {int(k): v for k, v in table.items()}
    jobs = []
    for key in keys:
        name, what, voices = TRACKS[key]
        for i, track in enumerate(voices):
            jobs.append((key, i, track, table))
    outs = pmap(render_voice, jobs)
    lines = []
    for key in keys:
        name, what, voices = TRACKS[key]
        ys = [y for (k, i, _, _), y in zip(jobs, outs) if k == key]
        n = min(len(y) for y in ys)
        y = sum(y[:n] for y in ys)
        gain = 0.5 / 0.8 if len(ys) == 1 else 0.5 / 0.8 / 3.0     # 0.8 V -> -6 dBFS; the chord sums eight
        write_wav(os.path.join(HERE, name), y, gain)
        lines.append('%-32s %5.2f s  peak %.3f V  %s' % (name, n / FS, float(np.max(np.abs(y))), what))
        print(lines[-1], flush=True)
    print('ngspice runs that stalled and were retried: %d; repeated for a skipped reset: %d' % (rdco.STALLS, rdco.SKIPS))


if __name__ == '__main__':
    main()
