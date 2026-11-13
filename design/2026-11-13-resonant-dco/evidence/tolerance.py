#!/usr/bin/env python3
"""Does the sine survive real parts?

The library's LM13700 model has perfectly matched transistors and the
netlists carry nominal values. This puts back what real parts bring: each
amplifier's input offset, 1 % resistors, 5 % capacitors, the followers'
offsets, the reset switches' resistance and charge injection, the
comparators' offsets, temperature, the supply rails' spread and the
exponential converter's own spread. Each sample is a different unit; in each,
the firmware's servo has to find the tuning for three notes from the nominal
starting codes, and the distortion at lock is recorded.

Part 2 walks the LM13700's input offset out to its datasheet maximum, one
amplifier at a time, because that is the largest single thing the model lacks.

The draws are seeded, so the run repeats exactly.
"""
import argparse, sys
import numpy as np
from common import *
import bench, rdco
from req1_sine import nominal_code, Q_ZERO

NOTES = (24, 69, 120)


def draw(rng):
    u = lambda lo, hi: float(rng.uniform(lo, hi))
    p = {}
    for i in range(1, 11):
        p['e_r%d' % i] = u(-0.01, 0.01)              # 1 % resistors
    p['e_c1'], p['e_c2'] = u(-0.05, 0.05), u(-0.05, 0.05)     # 5 % C0G
    for k in (1, 2, 3):                               # LM13700 VOS: 0.4 mV typ, 4 mV max
        p['vos%d' % k] = float(np.clip(rng.normal(0, 0.6e-3), -4e-3, 4e-3))
    p['fol_vos1'], p['fol_vos2'] = u(-1.6e-3, 1.6e-3), u(-1.6e-3, 1.6e-3)   # TLV9064 max
    p['sw_ron'] = u(6.0, 20.0)                        # 7.8 typ, 20 max
    p['sw_qinj'] = u(2.5e-12, 7.5e-12)                # 5 pC typ
    p['cmp_vos_l'], p['cmp_vos_b'] = u(-9e-3, 3e-3), u(-9e-3, 3e-3)     # STM32 comparator
    p['tc'] = u(0.0, 50.0)
    p['vpos'] = u(5.65, 6.45)
    p['vneg'] = u(-5.9, -5.1)
    p['avdd'] = u(3.2, 3.4)
    p['vtop'] = 1.8 * (1 + u(-0.01, 0.01))
    return p


def converter_spread(rng):
    """The exponential converter's unit-to-unit spread. For the stand-in:
    +-20 % in current, +-2 % in volts per octave."""
    return dict(ex_i0=0.35e-6 * (1 + float(rng.uniform(-0.2, 0.2))),
                ex_vpo=0.14 * (1 + float(rng.uniform(-0.02, 0.02))))


def job(a):
    tag, note, params = a
    f = rdco.midi_hz(note)
    try:
        h = bench.lock(note, nominal_code(f), Q_ZERO, iters=20, verbose=False, **params)
        last = h[-1]
        return dict(tag=tag, note=note, locked=bool(last['locked']), steps=len(h), thd=last['thd'],
                    thd20k=last['thd20k'], c1=float(last['ref']['c1']), c2=float(last['ref']['c2']),
                    lp_min=last['ref']['lp_min'], lp_max=last['ref']['lp_max'], fund=float(last['fund']),
                    code_f=last['code_f'], code_q=last['code_q'], params=params)
    except Exception as e:                             # a run that would not simulate is a result too
        return dict(tag=tag, note=note, locked=False, steps=0, thd=float('nan'), error=str(e)[-200:],
                    params=params)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--units', type=int, default=12)
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args()
    rep = Report('tolerance')
    rng = np.random.default_rng(a.seed)
    jobs = []
    for u in range(a.units):
        p = draw(rng)
        p.update(converter_spread(rng))
        for n in NOTES:
            jobs.append(('unit %d' % (u + 1), n, p))
    rows = pmap(job, jobs)
    rep('1. %d units, every part drawn from its tolerance, three notes each, servo from nominal codes' % a.units)
    rep('unit     T C   VOS mV (int1, int2, res)   | THD %% at lock, notes %s | lp centre mV, swing V' % (NOTES,))
    for u in range(a.units):
        rr = [r for r in rows if r['tag'] == 'unit %d' % (u + 1)]
        p = rr[0]['params']
        rep('%-7s %5.1f   %+5.2f %+5.2f %+5.2f          | %s | %+6.1f  %.3f..%.3f' % (
            rr[0]['tag'], p['tc'], 1e3 * p['vos1'], 1e3 * p['vos2'], 1e3 * p['vos3'],
            '  '.join(('%.3f' % r['thd']) if r['locked'] else ('%.3f*' % r['thd']) for r in rr),
            1e3 * rr[1].get('c1', float('nan')), rr[1].get('lp_min', float('nan')), rr[1].get('lp_max', float('nan'))))
    ok = [r for r in rows if r['locked']]
    worst = max(rows, key=lambda r: r['thd'] if r['thd'] == r['thd'] else 1e9)
    rep('   (* = the servo had not reported lock when the run stopped)')
    rep.check(len(ok) == len(rows), 'the servo locked in %d of %d cases' % (len(ok), len(rows)))
    rep.check(worst['thd'] < 1.0, 'worst THD %.3f %% (%s, note %d)' % (worst['thd'], worst['tag'], worst['note']))

    rep('')
    rep('2. LM13700 input offset walked to its maximum, one amplifier at a time (A4, all else nominal)')
    rep('   amplifier        VOS mV | locked  THD %   lp centre mV   lp swing V (rails 0.02 to 3.28)')
    jobs = []
    for name, key in (('integrator 1', 'vos1'), ('integrator 2', 'vos2')):
        for v in (-4e-3, -2e-3, -1e-3, 1e-3, 2e-3, 4e-3):
            jobs.append(('%s %+.0f' % (name, 1e3 * v), 69, {key: v}))
    rows2 = pmap(job, jobs)
    for r in rows2:
        rep('   %-22s | %s   %.3f   %+7.1f      %.3f..%.3f' % (
            r['tag'], 'yes' if r['locked'] else 'no ', r['thd'], 1e3 * r.get('c1', float('nan')),
            r.get('lp_min', float('nan')), r.get('lp_max', float('nan'))))
    w2 = max(rows2, key=lambda r: r['thd'] if r['thd'] == r['thd'] else 1e9)
    rep.check(w2['thd'] < 1.0, 'at the datasheet maximum offset (4 mV): worst THD %.3f %%' % w2['thd'])
    rep('ngspice runs that stalled and were retried: %d; repeated for a skipped reset: %d' % (rdco.STALLS, rdco.SKIPS))
    save('tolerance.json', dict(units=rows, offsets=rows2))
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
