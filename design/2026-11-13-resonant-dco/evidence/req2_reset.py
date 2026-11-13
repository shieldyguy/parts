#!/usr/bin/env python3
"""Requirement 2: the microcontroller can reset the integrators, and set the
level they reset to.

The reset is the voice timer's pulse closing one analog switch on each
integrator's capacitor; the levels are DAC voltages. This measures, on the
complete voice (sim/bench.cir):

  a. lp's reset level swept over its range (below the centre, as it is used): what the capacitor is actually
     left at, against what the DAC asked for;
  b. bp's reset level swept either side of centre, likewise;
  c. the hard case: the pair set ringing at 3.3 times the top note's pitch,
     so each reset finds the capacitors far from their levels and has 1 us to
     move them. How far off they still are when the switch opens, and how
     long the capacitor took to arrive.
"""
import sys
import numpy as np
from common import *
import bench, rdco
from req1_sine import nominal_code, Q_ZERO


def at_reset(d, k):
    """The two capacitors around reset k: just before, at the end of the
    pulse, and after the switch has opened."""
    t, T, w = d['time'], d['_T'], d['_twin']
    t0 = k * T
    g = lambda name, tt: float(np.interp(tt, t, d[name]))
    r = {}
    for nm, vec in (('lp', 'v(x1.xv.c2)'), ('bp', 'v(x1.xv.c1)')):
        v = d[vec]
        pre, end, post = g(vec, t0 - 30e-9), g(vec, t0 + w - 5e-9), g(vec, t0 + w + 150e-9)
        seg = (t >= t0) & (t <= t0 + w)
        far = np.nonzero(np.abs(v[seg] - end) > 1e-3)[0]
        settle = (t[seg][far[-1]] - t0) if len(far) else 0.0
        r[nm] = dict(pre=pre, end=end, post=post, settle=settle)
    return r


def job(a):
    kind, note, cf, cq, cl, cl2 = a
    period, pulse = bench.note_timer(note)
    d = bench.run(period, pulse, cf, cq, cl, code_l2=cl2, ncyc=8)
    r = at_reset(d, 6)
    return dict(kind=kind, note=note, level=bench.dac(cl), level2=bench.dac(cl2), pulse=pulse / bench.F_TIM,
                lp=r['lp'], bp=r['bp'], lp_pp=float(np.ptp(d['v(lp)'][d['time'] > 4 * d['_T']])))


def main():
    rep = Report('req2_reset')
    rep('Requirement 2: the MCU resets the integrators and sets the level they reset to')
    h = bench.lock(69, nominal_code(440.0), Q_ZERO, iters=8, verbose=False)
    cf, cq = h[-1]['code_f'], h[-1]['code_q']
    jobs = []
    for amp in (0.1, 0.2, 0.4, 0.6, 0.8):
        jobs.append(('a', 69, cf, cq, int(round((bench.VREF - amp) / bench.VREFP * 4096)), 2048))
    for l2 in (-0.3, -0.1, 0.1, 0.3):
        jobs.append(('b', 69, cf, cq, bench.LEVEL_CODE, int(round((bench.VREF + l2) / bench.VREFP * 4096))))
    for note in (127, 96):
        jobs.append(('c', note, nominal_code(3.3 * rdco.midi_hz(note)), Q_ZERO - 160, bench.LEVEL_CODE, 2048))
    rows = pmap(job, jobs)

    rep('a. lp reset level (A4, pair tuned): asked for -> capacitor at the end of the pulse -> after the switch opens')
    worst = 0.0
    worst_sine = 0.0
    for r in [x for x in rows if x['kind'] == 'a']:
        e_end = r['lp']['end'] - r['level']
        e_post = r['lp']['post'] - r['level']
        worst_sine = max(worst_sine, abs(e_end))
        rep('   %.4f V -> %+.2f mV -> %+.2f mV      (wave then swings %.3f V peak to peak)' % (
            r['level'], 1e3 * e_end, 1e3 * e_post, r['lp_pp']))
    rep('b. bp reset level:')
    for r in [x for x in rows if x['kind'] == 'b']:
        e_end = r['bp']['end'] - r['level2']
        e_post = r['bp']['post'] - r['level2']
        worst_sine = max(worst_sine, abs(e_end))
        rep('   %.4f V -> %+.2f mV -> %+.2f mV' % (r['level2'], 1e3 * e_end, 1e3 * e_post))
    rep('c. the hard case, pair ringing at 3.3 times the pitch:')
    slow = 0.0
    for r in [x for x in rows if x['kind'] == 'c']:
        for nm, lv in (('lp', r['level']), ('bp', r['level2'])):
            x = r[nm]
            worst = max(worst, abs(x['end'] - lv))
            slow = max(slow, x['settle'] / r['pulse'])
            rep('   note %3d %s: found %+.3f V from its level, left %+.2f mV from it; within 1 mV after %.0f ns of a %.0f ns pulse' % (
                r['note'], nm, x['pre'] - lv, 1e3 * (x['end'] - lv), 1e9 * x['settle'], 1e9 * r['pulse']))
    rep('')
    quiet = [x for x in rows if x['kind'] != 'c']
    ped = [x['lp']['post'] - x['lp']['end'] for x in quiet] + [x['bp']['post'] - x['bp']['end'] for x in quiet]
    rep('What the switch leaves when it opens (charge injection, 5 pC typ on the sheet\'s test): %+.2f to %+.2f mV.' % (
        1e3 * min(ped), 1e3 * max(ped)))
    rep('It is the same every period, so it shifts the level by that much and adds no distortion.')
    rep('In the hard case the capacitor is held a few mV short: the integrator is still pushing up to')
    rep('half a milliamp through the switch\'s 7.8 ohm. In the sine the integrator current at the reset')
    rep('point is near zero, so it does not arise there.')
    rep.check(worst_sine < 0.2e-3, 'sine: capacitors within %.2f mV of the level asked for at the end of the pulse' % (1e3 * worst_sine))
    rep.check(worst < 5e-3, 'hard case: within %.1f mV (%.1f %% of a 0.8 V level)' % (1e3 * worst, 100 * worst / 0.8))
    rep.check(slow < 0.5, 'the slowest reset was within 1 mV of where it ended after %.0f %% of the pulse' % (100 * slow))
    save('req2_reset.json', rows)
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
