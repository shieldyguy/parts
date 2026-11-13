#!/usr/bin/env python3
"""Requirement 6: pitch within 1 cent for every MIDI note.

Two parts.
1. Arithmetic, all 128 notes: the timer's whole-number period against equal
   temperament, plus the crystal's tolerance (mcu/notes.py).
2. Simulation, a few notes: the period of the analog output is measured from
   its own zero crossings and compared with the timer's period, with the
   analog pair tuned right, then deliberately 1 % flat and 1 % sharp. The
   pitch must not move: the timer holds it, the pair only shapes the wave.
"""
import math, sys
import numpy as np
from common import *
import bench, rdco
sys.path.insert(0, os.path.join(ROOT, 'mcu'))
import notes as notetable
from req1_sine import nominal_code, Q_ZERO


def out_period(d, k0, k1):
    """Mean period of lp between its first upward centre crossings after
    reset k0 and after reset k1."""
    t, v = d['time'], d['v(lp)'] - np.mean(d['v(lp)'][d['time'] > k0 * d['_T']])
    T = d['_T']
    def up(k):
        m = np.nonzero((t[:-1] >= k * T + 0.5 * T) & (v[:-1] < 0) & (v[1:] >= 0))[0][0]
        return t[m] - v[m] * (t[m + 1] - t[m]) / (v[m + 1] - v[m])
    return (up(k1) - up(k0)) / (k1 - k0)


def job(a):
    note, off = a
    period, pulse = bench.note_timer(note)
    f = rdco.midi_hz(note)
    h = bench.lock(note, nominal_code(f), Q_ZERO, iters=8, verbose=False)
    cf, cq = h[-1]['code_f'], h[-1]['code_q']
    d = bench.run(period, pulse, cf + off, cq, bench.LEVEL_CODE, ncyc=12)
    To = out_period(d, 3, 10)
    return dict(note=note, f=f, off=off, f_timer=bench.F_TIM / period, f_out=1 / To,
                cents_vs_timer=rdco.cents((1 / To) / (bench.F_TIM / period), 1),
                cents_vs_et=rdco.cents((1 / To) / f, 1),
                detune=bench.referee(d)['detune'])


def main():
    rep = Report('req6_pitch')
    rep('Requirement 6: pitch within 1 cent for every MIDI note')
    rows = notetable.table()
    xtal = notetable.cents(1 + (notetable.XTAL_PPM + notetable.AGING_PPM) * 1e-6, 1)
    worst = max(rows, key=lambda r: abs(r['cents']))
    rep('1. Timer arithmetic, 128 notes, timer clock %d Hz:' % notetable.F_TIM)
    rep('   worst rounding %+.4f cents (note %d); crystal and aging +-%.4f cents' % (
        worst['cents'], worst['note'], xtal))
    rep.check(all(abs(r['cents']) + xtal < 1.0 for r in rows),
              'every note within 1 cent: worst case %.4f cents' % (abs(worst['cents']) + xtal))
    rep.check(all(float(r['psc'] + 1).is_integer() and float(r['arr'] + 1).is_integer() for r in rows),
              'every period is a whole number of timer ticks (no fractional divider anywhere)')
    rep('')
    rep('2. Simulated output period, analog pair tuned right and then mistuned by 4 DAC codes (1 %):')
    rep('note   f equal Hz   f timer Hz    f out Hz    | pair off by | out vs timer   out vs equal temperament')
    res = pmap(job, [(n, o) for n in (0, 36, 69, 108, 127) for o in (0, -4, 4)])
    for r in res:
        rep('%4d  %10.4f  %10.4f  %10.4f   |  %+6.2f %%   | %+8.5f cents   %+8.5f cents' % (
            r['note'], r['f'], r['f_timer'], r['f_out'], 100 * r['detune'], r['cents_vs_timer'], r['cents_vs_et']))
    rep('')
    rep.check(max(abs(r['cents_vs_timer']) for r in res) < 0.01,
              'the output period is the timer period to within %.5f cents, mistuned or not' % (
                  max(abs(r['cents_vs_timer']) for r in res)))
    rep.check(max(abs(r['cents_vs_et']) for r in res) + xtal < 1.0,
              'simulated pitch plus crystal tolerance within 1 cent: %.4f cents worst' % (
                  max(abs(r['cents_vs_et']) for r in res) + xtal))
    save('req6_pitch.json', res)
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
