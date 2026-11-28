#!/usr/bin/env python3
"""The LM13700's input offset on the house 3.3 V core: one integrator at a
time out to the datasheet's 4 mV, then both together, all four corners, at the
full 0.8 V level. The 11/13 core failed one single corner at 0.8 V and three
of the four double corners at 0.65 V (evidence/tolerance.py). Run with
RDCO_CORE=33."""
import sys
from common import *
import bench, rdco
from req1_sine import nominal_code, Q_ZERO


def job(a):
    tag, params = a
    try:
        h = bench.lock(69, nominal_code(440.0), Q_ZERO, iters=24, verbose=False, **params)
        r = h[-1]
        return dict(tag=tag, params=params, locked=bool(r['locked']), steps=len(h), thd=r['thd'],
                    lp_min=r['ref']['lp_min'], lp_max=r['ref']['lp_max'], bp_min=r['ref']['bp_min'], bp_max=r['ref']['bp_max'])
    except Exception as e:
        return dict(tag=tag, params=params, locked=False, steps=0, thd=float('nan'), error=str(e)[-200:])


def main():
    if not bench.CORE33:
        print('run with RDCO_CORE=33')
        return 2
    rep = Report('offset33')
    jobs = [('nominal', {})]
    for name, key in (('integrator 1', 'vos1'), ('integrator 2', 'vos2')):
        for v in (-4e-3, -2e-3, 2e-3, 4e-3):
            jobs.append(('%s %+.0f mV' % (name, 1e3 * v), {key: v}))
    for v1 in (-4e-3, 4e-3):
        for v2 in (-4e-3, 4e-3):
            jobs.append(('both: %+.0f, %+.0f mV' % (1e3 * v1, 1e3 * v2), dict(vos1=v1, vos2=v2)))
    rows = pmap(job, jobs)
    rep('LM13700 input offset on the 3.3 V core, A4, level 0.8 V, servo from nominal codes (the op amps reach 0.02 to 3.28 V)')
    rep('offset                  | locked steps  THD %   lp swing V      bp swing V')
    for r in rows:
        rep('%-23s | %s    %2d    %6.3f   %.3f..%.3f   %.3f..%.3f' % (
            r['tag'], 'yes' if r['locked'] else 'no ', r['steps'], min(r['thd'], 99.999),
            r.get('lp_min', float('nan')), r.get('lp_max', float('nan')), r.get('bp_min', float('nan')), r.get('bp_max', float('nan'))))
    good = [r for r in rows if r['locked'] and r['thd'] < 1.0]
    rep('')
    rep.check(len(good) == len(rows), 'the sine holds under 1 %% at the full level in %d of %d cases, the datasheet limit on both integrators at once included (worst THD %.3f %%)' % (
        len(good), len(rows), max(r['thd'] if r['thd'] == r['thd'] else 99.0 for r in rows)))
    save('offset33.json', rows)
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
