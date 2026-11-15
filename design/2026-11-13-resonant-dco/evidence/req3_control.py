#!/usr/bin/env python3
"""Requirement 3: the microcontroller controls the frequency and the resonance.

Frequency: the frequency DAC code is swept across its range with the voice
left to ring on its own from its reset levels (no resets), and the
resonant frequency is read off lp's zero crossings. Shows the range covers
every MIDI note with room above, and how many DAC codes there are per octave
(this is the exponential converter's law as the circuit sees it).

Resonance: the resonance DAC code is swept at one frequency, again ringing
free, and 1/Q is read from how fast the ring dies (or grows). Shows the range
from a ring that sustains to one that dies in a cycle, and the code at which
it neither gains nor loses.
"""
import math, sys
import numpy as np
from common import *
import bench, rdco
from req1_sine import nominal_code, Q_ZERO


def ring(code_f, code_q, f_guess, ncyc=9):
    period = int(round(bench.F_TIM / f_guess))
    T = period / bench.F_TIM
    if bench.CORE33:
        # the 3.3 V deck starts at rest (tools/bench.py): one reset, once the level has had a millisecond, sets it ringing
        t0 = max(T, 1e-3)
        d = bench.run(period, 170, code_f, code_q, bench.LEVEL_CODE, ncyc=ncyc, resets=[t0], tstop=t0 + (ncyc + 0.2) * T)
    else:
        t0 = 0.0
        d = bench.run(period, 170, code_f, code_q, bench.LEVEL_CODE, ncyc=ncyc, resets=[], tstop=(ncyc + 0.2) * T)
    t, v = d['time'], d['v(lp)'] - bench.VREF
    m = t > t0 + 1.2e-6
    t, v = t[m], v[m]
    c = 0.5 * (v.max() + v.min()) if len(v) else 0.0
    # upward crossings of the centre of the swing, taken over the first cycles
    lo, hi = v[:-1] - c, v[1:] - c
    i = np.nonzero((lo < 0) & (hi >= 0))[0]
    tc = t[i] - lo[i] * (t[i + 1] - t[i]) / (hi[i] - lo[i])
    f = (len(tc) - 1) / (tc[-1] - tc[0]) if len(tc) >= 3 else float('nan')
    # peaks, for the decay
    pk = [float(v[a:b].max()) for a, b in zip(i[:-1], i[1:])] if len(i) >= 3 else []
    return f, pk, v


def job_f(code):
    cv = bench.dac(code)
    if bench.CORE33:
        guess = 23.2e6 * 0.5 * (1.65 / 62e3) * math.exp(3.10 * (cv - 1.65))
    else:
        guess = 23.2e6 * 0.35e-6 * 2 ** ((cv - 0.25) / 0.14)
    f, pk, _ = ring(code, Q_ZERO, guess)
    return dict(code=code, cv=cv, f=f)


def job_q(code):
    """1/Q from the ring's swings: each half cycle's swing is a fixed fraction
    of the one before, exp(-pi*z/sqrt(1-z*z)) with z = 1/(2Q). Swings, not
    peaks, so where the centre sits does not matter."""
    cf = nominal_code(440.0)
    _, _, v = ring(cf, code, 440.0, ncyc=9)
    dv = np.diff(v)
    turn = np.nonzero((dv[:-1] > 0) != (dv[1:] > 0))[0] + 1
    ext = [float(v[0])] + [float(v[i]) for i in turn]
    sw = [abs(b - a) for a, b in zip(ext, ext[1:])]
    sw = [x for x in sw if x > 20e-3][:4]       # the first few swings, while they are well above anything else
    if len(sw) >= 2:
        L = float(np.mean([math.log(a / b) for a, b in zip(sw, sw[1:])]))
        z = L / math.sqrt(math.pi ** 2 + L ** 2)
        d = 2 * z
    else:
        d = float('nan')
    iq = max(0.0, (2.9 - bench.dac(code)) / 10e3) if bench.CORE33 else max(0.0, (1.8 - bench.dac(code)) / 12e3)
    return dict(code=code, cvq=bench.dac(code), iq=iq, damp=d,
                swings=sw[:4])


def main():
    rep = Report('req3_control')
    rep('Requirement 3: the MCU controls the frequency and the resonance')
    codes = [500, 760, 1020, 1280, 1540, 1800, 2060, 2320, 2580, 2840, 3100, 3360, 3600, 3695]
    rows = pmap(job_f, codes)
    rep('Frequency DAC code -> resonant frequency (ringing free, 27 C)')
    rep('  code    volts     Hz        octaves from the first   codes per octave')
    prev = None
    for r in rows:
        octs = math.log2(r['f'] / rows[0]['f'])
        cpo = (r['code'] - prev['code']) / math.log2(r['f'] / prev['f']) if prev else float('nan')
        rep('  %4d   %.4f  %10.3f      %6.3f              %s' % (
            r['code'], r['cv'], r['f'], octs, '%.1f' % cpo if prev else ''))
        prev = r
    fmin, fmax = rows[0]['f'], rows[-1]['f']
    rep.check(fmin < rdco.midi_hz(0) and fmax > rdco.midi_hz(127),
              'range %.2f Hz to %.0f Hz covers note 0 (%.2f Hz) to note 127 (%.0f Hz)' % (
                  fmin, fmax, rdco.midi_hz(0), rdco.midi_hz(127)))
    mono = all(b['f'] > a['f'] for a, b in zip(rows, rows[1:]))
    rep.check(mono, 'frequency rises with code throughout')
    cpo = (rows[-2]['code'] - rows[0]['code']) / math.log2(rows[-2]['f'] / rows[0]['f'])
    rep('  one DAC code moves the frequency %.3f %% (%.1f cents): the step the servo can trim to' % (
        100 * (2 ** (1 / cpo) - 1), 1200 / cpo))

    rep('')
    qcodes = [3640, 3600, 3590, 3585, 3580, 3560, 3520, 3440, 3280, 2960, 2320, 1040]
    qrows = pmap(job_q, qcodes)
    rep('Resonance DAC code -> 1/Q at 440 Hz (ringing free)')
    rep('  code    Iq uA      1/Q          Q')
    for r in qrows:
        d = r['damp']
        rep('  %4d   %7.3f   %+8.4f   %s' % (r['code'], 1e6 * r['iq'], d,
                                            ('%.1f' % (1 / d)) if d > 1e-4 else ('sustains or grows' if d == d else 'dies without overshoot')))
    good = [r for r in qrows if r['damp'] == r['damp']]
    rep.check(min(r['damp'] for r in good) < 0 and max(r['damp'] for r in good) > 0.3,
              '1/Q from %+.3f (the ring grows) to %.2f, through zero' % (
                  min(r['damp'] for r in good), max(r['damp'] for r in good)))
    lin = [r for r in good if 0.02 < r['damp'] < 0.5]
    if len(lin) >= 2:
        slope = (lin[-1]['damp'] - lin[0]['damp']) / (lin[-1]['code'] - lin[0]['code'])
        rep('  1/Q moves %.4f %% per DAC code' % (100 * abs(slope)))
    save('req3_control.json', dict(freq=rows, res=qrows))
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
