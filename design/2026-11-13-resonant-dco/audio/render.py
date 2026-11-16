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

C33 = bench.CORE33                 # RDCO_CORE=33: the board's voice (sim/play33.cir), files in audio/core33
DECK = os.path.join(ROOT, 'sim', 'play33.cir' if C33 else 'play.cir')
DEST = os.path.join(HERE, 'core33') if C33 else HERE
LEAD = 1.2e-3 if C33 else 0.0      # the 3.3 V deck does not start settled (tools/bench.py): every piece is run
                                   # this much longer at the front and that stretch thrown away
FS = 48000
OVER = 32                       # the simulation is first laid on a 1.536 MHz grid
CODES = os.path.join(OUT, 'codes.json')
Q_PER_CODE = bench.Q_PER_CODE if C33 else -0.0003      # 1/Q per resonance DAC code (evidence/req3_control.py)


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
# A track is simulated in pieces of at most CHUNK resets. Every reset puts both
# integrators back on their levels, so a piece can start cold at any reset; it
# is started one period early and that period thrown away, so that what is
# kept began with a real reset (switch, charge injection and all) and not with
# the simulator's starting values. Pieces run side by side and a piece that
# will not simulate is retried alone.

CHUNK = 250           # resets in a piece
CHUNK_T = 0.20        # or this many seconds, whichever comes first


def pwl(points):
    out, last = [], None
    for t, v in points:
        if last is not None and t <= last:
            t = last + 1e-9
        out.append('%r %r' % (t, v))
        last = t
    return 'PWL(' + ' '.join(out) + ')'


def pieces(recs, total):
    """Split a track's resets into pieces: (first reset kept, one past the last)."""
    out, i = [], 0
    n = len(recs)
    while i < n:
        j = i + 1
        while j < n and j - i < CHUNK and recs[j][0] - recs[i][0] < CHUNK_T:
            j += 1
        out.append((i, j))
        i = j
    return out


def simulate_piece(a):
    """One piece. Returns the output on the 1.536 MHz grid for the samples that
    fall in the piece, as (first sample number, samples)."""
    import re
    tag, recs, i, j, total = a
    rdco.STALLS = rdco.SKIPS = 0
    pre = max(i - 1, 0)                        # start one reset early
    while pre > 0 and recs[i][0] - recs[pre][0] < LEAD:
        pre -= 1
    t_keep = recs[i][0] if i > 0 else 0.0
    t_end = recs[j][0] if j < len(recs) else total
    part = list(recs[pre:j])
    if LEAD and recs[i][0] - recs[pre][0] < LEAD:
        # the track's own start: the first reset's settings repeated before time zero
        per = max(recs[pre + 1][0] - recs[pre][0], 20e-6) if pre + 1 < len(recs) else 1e-3
        k = int(math.ceil((LEAD - (recs[i][0] - recs[pre][0])) / per))
        part = [(recs[pre][0] - m * per,) + tuple(recs[pre][1:]) for m in range(k, 0, -1)] + part
    t_org = part[0][0]
    wmin = min(r[1] for r in part)
    times = [r[0] - t_org for r in part]
    tstop = t_end - t_org + 20e-6
    raw = os.path.join(ROOT, 'sim', tag + '.raw')
    d = None
    # Some pairs of DAC codes ngspice will not get through whatever the step (evidence: bench.lock steps
    # past them too). A piece that stalls is run again with its resonance codes one or two codes off: that
    # is 0.06 % of 1/Q a code, and it is counted (NUDGED).
    for nudge in (0, 1, -1, 2, -2, 3, -3):
        shifted = [r[:3] + (r[3] + nudge,) + r[4:] for r in part]
        cv = {k: [(0.0, bench.dac(shifted[0][2 + k]))] for k in range(3)}
        for r in shifted[1:]:
            for k in range(3):
                v = bench.dac(r[2 + k])
                if cv[k][-1][1] != v:
                    cv[k].append((r[0] - t_org + 0.2e-6, cv[k][-1][1]))
                    cv[k].append((r[0] - t_org + 1.2e-6, v))
        for k in range(3):
            cv[k].append((tstop + 1e-3, cv[k][-1][1]))
        edge = [5e-9]
        step = [6 * wmin]

        def edit(text):
            text = rdco.use_reset_times(text, times, wmin, 3.3, edge[0])
            for name, k in (('VCF dcf', 0), ('VCQ dcq', 1), ('VCL dcl', 2)):
                text = re.sub(r'^%s 0 \{\w+\}$' % name, '%s 0 %s' % (name, pwl(cv[k])), text, count=1, flags=re.M)
            return text.replace('write play.raw', 'write %s.raw' % tag)

        start = dict(cvf=cv[0][0][1], cvq=cv[1][0][1], cvl=cv[2][0][1])
        for attempt in range(6 if nudge else 10):
            try:
                if os.path.exists(raw):
                    os.unlink(raw)
                rdco.run(DECK, dict(tstop=tstop, tstep=step[0], **start), edit=edit, timeout=3600)
                d = rdco.read_raw(raw)
                os.unlink(raw)
                rdco.check_reset_times(d['time'], d['v(reset)'], [t for t in times if 0 < t < tstop - 5e-6], wmin)
                break
            except rdco.SkippedReset:
                rdco.SKIPS += 1
                step[0] *= 0.5
                d = None
            except (rdco.Stalled, FileNotFoundError):
                edge[0] *= 1.07                     # see rdco.Stalled
                step[0] *= 0.93
                d = None
        if d is not None:
            if nudge:
                rdco.STALLS += 1000                 # thousands: pieces whose resonance codes were nudged
            break
    else:
        raise RuntimeError('ngspice would not get through %s' % tag)
    fs = FS * OVER
    n0 = int(math.ceil(t_keep * fs))
    n1 = int(math.ceil(t_end * fs))
    tt = np.arange(n0, n1) / fs - t_org
    return n0, np.interp(tt, d['time'], d['v(lp)']).astype(np.float32), rdco.STALLS, rdco.SKIPS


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


def record(x):
    """The output on the 1.536 MHz grid, as 48 kHz samples."""
    x = x.astype(np.float64) - bench.VREF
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
    """Turn a track into a list of resets, each (time, pulse width, frequency
    code, resonance code, level code) holding from that reset to the next.
    clock=None: the voice timer (whole 170 MHz ticks per period). clock=fs: a
    phase accumulator running at fs, the control for the aliasing comparison."""
    recs = []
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
            # below the centre on the 11/13 core (see README); above it on the 3.3 V core
            cl = int(round((bench.VREF + (level if C33 else -level)) / bench.VREFP * 4096))
            if recs and tr <= recs[-1][0]:
                continue                        # two resets on one clock edge: the control only
            recs.append((tr, width, cf, cq, cl))
        if clock:
            t = t_end
    return recs, sum(s['dur'] for s in track)


def env(attack, hold_level, end_level):
    """A level that rises in `attack` (a fraction of the segment) and then
    falls away to end_level: an envelope made with the reset level alone."""
    return lambda u: hold_level * u / attack if u < attack else hold_level + (end_level - hold_level) * (u - attack) / (1 - attack)


def fade(level=0.8, edge=0.03):
    return lambda u: level * min(1.0, u / edge, (1 - u) / edge)


C3 = 130.8128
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
    # three voices on C3, reset together, each ringing at one formant of "a" then "e": the sketch
    # audio/sketch.py makes of this (2_vowels) is the formula; this is the circuit
    '7': ('7_vowel_a_e.wav', 'three voices on C3, each ringing at one formant: "a" gliding to "e"',
          [[seg(1.0, 48, ratio=F0 / C3, damp=BWF / F0, level=fade(LV, 0.08)),
            seg(0.3, 48, ratio=(lambda u, F0=F0, F1=F1: (F0 + (F1 - F0) * u) / C3), damp=(lambda u, F0=F0, F1=F1, BWF=BWF: BWF / (F0 + (F1 - F0) * u)), level=LV),
            seg(1.0, 48, ratio=F1 / C3, damp=BWF / F1, level=(lambda u, LV=LV: LV * min(1.0, (1 - u) / 0.15)))]
           for F0, F1, BWF, LV in ((730.0, 530.0, 80.0, 0.8), (1090.0, 1840.0, 100.0, 0.4), (2440.0, 2480.0, 150.0, 0.13))]),
}


def main():
    keys = sys.argv[1:] or list(TRACKS)
    notes = set(range(24, 121, 6)) | set(CHORD) | set(ARP) | {45, 69}
    table = codes_for(notes)
    table = {int(k): v for k, v in table.items()}
    jobs, spans = [], {}
    for key in keys:
        name, what, voices = TRACKS[key]
        for v, track in enumerate(voices):
            recs, total = build(track, table, 48000.0 if key == '6b' else None)
            spans[(key, v)] = total
            for (i, j) in pieces(recs, total):
                jobs.append(('play_%s_%d_%d' % (key, v, i), recs, i, j, total))
    print('%d tracks, %d pieces to simulate' % (len(keys), len(jobs)), flush=True)
    outs = pmap(simulate_piece, jobs)
    stalls = sum(o[2] for o in outs)
    skips = sum(o[3] for o in outs)
    for key in keys:
        name, what, voices = TRACKS[key]
        ys = []
        for v in range(len(voices)):
            n = int(math.ceil(spans[(key, v)] * FS * OVER))
            x = np.full(n, bench.VREF, dtype=np.float32)
            for job, (n0, seg_x, _, _) in zip(jobs, outs):
                if job[0].startswith('play_%s_%d_' % (key, v)):
                    k = min(len(seg_x), n - n0)
                    if k > 0:
                        x[n0:n0 + k] = seg_x[:k]
            ys.append(record(x))
        m = min(len(y) for y in ys)
        y = sum(y[:m] for y in ys)
        gain = 0.5 / 0.8 if len(ys) == 1 else 0.5 / 0.8 / 3.0     # 0.8 V -> -6 dBFS; the chord sums eight
        os.makedirs(DEST, exist_ok=True)
        write_wav(os.path.join(DEST, name), y, gain)
        print('%-32s %5.2f s  peak %.3f V  %s' % (name, m / FS, float(np.max(np.abs(y))), what), flush=True)
    print('ngspice runs that stalled and were retried: %d; repeated for a skipped reset: %d; pieces run with the resonance code nudged: %d' % (stalls % 1000, skips, stalls // 1000))


if __name__ == '__main__':
    main()
