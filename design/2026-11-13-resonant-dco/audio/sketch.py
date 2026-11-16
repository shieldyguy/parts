#!/usr/bin/env python3
"""Sketches: what the voice can do besides the sine, in seconds instead of hours.

NOT the circuit simulation. Between two resets a voice is two integrators in a
loop with damping, and that has an exact answer: reset to (lp, bp) = (level, 0),

    lp(t) = level * exp(-a t) * (cos(wd t) + (a / wd) sin(wd t))
    a = (1/Q) * w / 2,   wd = w * sqrt(1 - (1/Q)^2 / 4),   w = 2 pi * resonant frequency

so a patch is rendered from the formula, with the same four things the
microcontroller holds for each voice on the board:

    the timer            when the voice is reset (its pitch, or a strike)
    the frequency DAC    the pair's own frequency, 6.7 Hz to 16 kHz
    the resonance DAC    1/Q, 0 to 0.7
    the level DAC        what lp is reset to, 0 to 0.8 V

A reset lands on a whole tick of the 160 MHz timer, as on the board. The wave
is laid on a 1.536 MHz grid and recorded the way audio/render.py records the
circuit (20 kHz low-pass, 48 kHz, 5 Hz high-pass). What the formula leaves
out: the 1 us reset window, the switches' kick, offsets, the converter's
step (4 cents a code) and drift. `RDCO_CORE=33 python3 audio/render.py` is the
circuit; a sketch worth keeping is confirmed there.

    python3 audio/sketch.py            every sketch into audio/sketch/
    python3 audio/sketch.py vowels     one
"""
import math, os, struct, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sketch')
FS, OVER = 48000, 32
F_TIM = 160e6
FR_MIN, FR_MAX, DAMP_MAX, LEVEL_MAX = 6.7, 16000.0, 0.7, 0.8      # the board's ranges (evidence/results33/req3_control.txt)


def hz(note):
    return 440.0 * 2.0 ** ((note - 69) / 12.0)


def lowpass_decimate(x, factor, taps_per=24, beta=12.0):
    n = taps_per * factor * 2 + 1
    k = np.arange(n) - (n - 1) / 2
    fc = 0.42 / factor
    h = 2 * fc * np.sinc(2 * fc * k) * np.kaiser(n, beta)
    h /= h.sum()
    return np.convolve(x, h, mode='same')[::factor]


def record(x):
    x = lowpass_decimate(lowpass_decimate(x.astype(np.float64), 4), 8)
    a = math.exp(-2 * math.pi * 5.0 / FS)
    y = np.empty_like(x)
    px, py = x[0], 0.0
    for i in range(len(x)):
        py = a * (py + x[i] - px)
        px = x[i]
        y[i] = py
    return y


def write_wav(name, chans, peak=0.7):
    """One array: mono. Two: left and right (the board mixes odd voices left, even right)."""
    chans = [np.asarray(c) for c in chans]
    m = min(len(c) for c in chans)
    g = peak / max(float(np.max(np.abs(c[:m]))) for c in chans)
    data = np.stack([np.clip(c[:m] * g, -1, 1) for c in chans], axis=1)
    b = bytearray()
    for frame in (data * (2 ** 23 - 1)).astype(np.int32):
        for s in frame:
            b += struct.pack('<i', int(s))[:3]
    os.makedirs(OUT, exist_ok=True)
    with wave.open(os.path.join(OUT, name), 'wb') as w:
        w.setnchannels(len(chans)); w.setsampwidth(3); w.setframerate(FS)
        w.writeframes(bytes(b))
    print('%-28s %5.2f s  %s' % (name, m / FS, 'stereo' if len(chans) == 2 else 'mono'))


def tick(t):
    return round(t * F_TIM) / F_TIM


def pitched(dur, f0, t0=0.0):
    """Reset times of a voice whose timer follows f0(t) Hz from t0 to t0 + dur: whole timer ticks a period."""
    out, t = [], t0
    while t < t0 + dur:
        out.append(t)
        t += max(round(F_TIM / f0(t)), 1) / F_TIM
    return np.array(out)


def voice(dur, resets, fr, damp, level):
    """One voice. resets: the times it is reset; fr (Hz), damp (1/Q) and level (V) are functions of
    time, read at each reset and held until the next, as the DACs' hold capacitors hold them."""
    resets = np.asarray(resets, dtype=np.float64)
    f = lambda v: v if callable(v) else (lambda t, v=v: v)
    fr, damp, level = f(fr), f(damp), f(level)
    F = np.clip(np.array([fr(t) for t in resets]), FR_MIN, FR_MAX)
    D = np.clip(np.array([damp(t) for t in resets]), 0.0, DAMP_MAX)
    L = np.clip(np.array([level(t) for t in resets]), 0.0, LEVEL_MAX)
    n = int(dur * FS * OVER)
    t = np.arange(n, dtype=np.float64) / (FS * OVER)
    k = np.searchsorted(resets, t, side='right') - 1
    live = k >= 0
    k = np.clip(k, 0, None)
    tau = t - resets[k]
    w = 2 * np.pi * F[k]
    a = 0.5 * D[k] * w
    wd = w * np.sqrt(1 - 0.25 * D[k] ** 2)
    y = L[k] * np.exp(-a * tau) * (np.cos(wd * tau) + (a / wd) * np.sin(wd * tau))
    y[~live] = 0.0
    return y.astype(np.float32)


def lin(points):
    """A function of time through (t, value) points, straight between them."""
    ts, vs = zip(*points)
    return lambda t: float(np.interp(t, ts, vs))


# ------------------------------------------------------------------ sketches

def struck(events, dur, nvoices=8):
    """Strikes shared out over the board's eight voices. events: (time, Hz, 1/Q, level). Each strike takes
    the voice that was struck longest ago and resets it once; a voice struck again loses its old tail,
    as it would on the board. Returns the eight waves."""
    v = [[] for _ in range(nvoices)]
    for e in sorted(events):
        k = min(range(nvoices), key=lambda i: v[i][-1][0] if v[i] else -1.0)
        v[k].append((tick(e[0]),) + tuple(e[1:]))
    out = []
    for ev in v:
        if not ev:
            out.append(np.zeros(int(dur * FS * OVER), dtype=np.float32)); continue
        ts = [e[0] for e in ev]
        at = lambda t, ts=ts: max(int(np.searchsorted(ts, t, side='right')) - 1, 0)
        out.append(voice(dur, ts, lambda t, ev=ev, at=at: ev[at(t)][1], lambda t, ev=ev, at=at: ev[at(t)][2],
                         lambda t, ev=ev, at=at: ev[at(t)][3]))
    return out


def pings():
    """Struck notes. A voice is reset ONCE, to the level, and left to ring: the timer is the strike, the
    frequency DAC is the pitch, 1/Q is how long it rings. Eight voices take the notes in turn, so the
    tails overlap. (Pitch here is the converter's, good to a DAC code, not the timer's.)"""
    tune = [(0.05, 72, 0.004), (0.35, 76, 0.004), (0.65, 79, 0.004), (0.95, 84, 0.004), (1.25, 79, 0.004),
            (1.55, 76, 0.004), (1.85, 72, 0.004), (2.45, 60, 0.002), (2.45, 67, 0.002), (2.45, 76, 0.002),
            (3.65, 74, 0.006), (3.80, 77, 0.006), (3.95, 81, 0.006), (4.10, 86, 0.006), (4.25, 89, 0.008),
            (4.85, 48, 0.0015), (4.85, 64, 0.003), (4.85, 71, 0.003), (4.85, 79, 0.004)]
    ys = struck([(t, hz(n), d, 0.8) for t, n, d in tune], 8.0)
    write_wav('1_pings.wav', [record(sum(ys[0::2])), record(sum(ys[1::2]))])


VOWELS = {     # the first three formants, Hz (Peterson and Barney, men), and how strong the upper two are
    'a': ((730, 1090, 2440), (0.50, 0.16)),
    'e': ((530, 1840, 2480), (0.35, 0.18)),
    'i': ((270, 2290, 3010), (0.25, 0.14)),
    'o': ((570, 840, 2410), (0.50, 0.08)),
    'u': ((300, 870, 2240), (0.35, 0.05)),
}
BW = (80.0, 100.0, 150.0)       # formant bandwidths, Hz: 1/Q = bandwidth / formant


def formants(seq, hold=0.9, glide=0.25):
    """[(t, (F1, F2, F3), (L1, L2, L3))] points for a run of vowels."""
    pts, t = [], 0.0
    for vname in seq:
        fs_, (l2, l3) = VOWELS[vname]
        for tt in (t, t + hold):
            pts.append((tt, fs_, (0.8, 0.8 * l2, 0.8 * l3)))
        t += hold + glide
    return pts, t - glide


def sung(seq, f0, dur_pad=0.3, t0=0.0):
    """Three voices on ONE pitch, reset together, each ringing at one formant: a sung vowel."""
    pts, dur = formants(seq)
    dur += dur_pad
    resets = pitched(dur, f0, t0)
    fade = lin([(0, 0), (0.08, 1), (dur - 0.25, 1), (dur, 0)])
    out = []
    for j in range(3):
        fr = lin([(t, f[j]) for t, f, l in pts])
        lv = lin([(t, l[j]) for t, f, l in pts])
        out.append(voice(dur, resets, fr, lambda t, fr=fr, j=j: BW[j] / fr(t), lambda t, lv=lv: lv(t) * fade(t)))
    return out, dur


def vowels():
    """a e i o u on C3 with a little vibrato: three voices, three formants."""
    f0 = lambda t: hz(48) * 2 ** (0.25 / 12 * math.sin(2 * math.pi * 5.2 * t) * min(1.0, t / 0.6))
    ys, dur = sung('aeiou', f0)
    write_wav('2_vowels.wav', [record(sum(ys))])


def choir():
    """Two notes a fifth apart, three voices each (six of the eight), moving through vowels out of step."""
    a, da = sung('oaeio', lambda t: hz(48) * 2 ** (0.18 / 12 * math.sin(2 * math.pi * 4.7 * t)))
    b, db = sung('uoaei', lambda t: hz(55) * 2 ** (0.18 / 12 * math.sin(2 * math.pi * 5.5 * t + 1.0)))
    m = min(len(a[0]), len(b[0]))
    write_wav('3_two_singers.wav', [record(sum(x[:m] for x in a) + 0.3 * sum(x[:m] for x in b)),
                                    record(sum(x[:m] for x in b) + 0.3 * sum(x[:m] for x in a))])


def strikes_to_pitch():
    """One voice, its resonance fixed at 880 Hz and ringing long. The timer starts as a slow strike
    (2 a second) and speeds up to 220 a second: the pings close up into a pitch with 880 Hz as its formant."""
    dur = 9.0
    rate = lambda t: 2.0 * (110.0 ** min(1.0, t / 7.5))
    resets = pitched(dur, rate)
    y = voice(dur, resets, 880.0, lin([(0, 0.006), (7.5, 0.03), (9, 0.03)]), lin([(0, 0.8), (8.6, 0.8), (9, 0)]))
    write_wav('4_strikes_to_pitch.wav', [record(y)])


def talking_bass():
    """A1 (55 Hz), one voice: the resonance swept up and down through the formant range, 1/Q 0.05."""
    dur = 6.0
    fr = lambda t: 250.0 * 10 ** (0.5 * (1 - math.cos(2 * math.pi * t / 2.0)))      # 250 Hz to 2.5 kHz and back, every 2 s
    y = voice(dur, pitched(dur, lambda t: hz(33)), fr, 0.05, lin([(0, 0), (0.05, 0.7), (5.6, 0.7), (6, 0)]))
    write_wav('5_talking_bass.wav', [record(y)])


def bells():
    """Struck, but each strike takes three voices at an inharmonic set of ratios (1, 2.76, 5.4), the upper
    ones weaker and dying faster: a bar or a bell. Eight voices, so a new strike cuts the oldest tails."""
    ev = []
    for t, note in [(0.1, 57), (1.3, 64), (2.5, 60), (3.7, 52), (4.3, 69), (5.5, 57)]:
        for ratio, d, lv in ((1.0, 0.0015, 0.8), (2.76, 0.004, 0.5), (5.40, 0.008, 0.3)):
            ev.append((t, hz(note) * ratio, d, lv))
    ys = struck(ev, 8.0)
    write_wav('6_bars.wav', [record(sum(ys[0::2])), record(sum(ys[1::2]))])


SKETCHES = dict(pings=pings, vowels=vowels, choir=choir, strikes=strikes_to_pitch, bass=talking_bass, bars=bells)

if __name__ == '__main__':
    for name in (sys.argv[1:] or list(SKETCHES)):
        SKETCHES[name]()
