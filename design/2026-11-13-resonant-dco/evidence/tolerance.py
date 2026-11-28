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
amplifier at a time, because that is the largest single thing the model lacks,
and it is where the design's limit is.

The draws are seeded, so the run repeats exactly.
"""
import argparse, sys
import numpy as np
from common import *
import bench, rdco
from req1_sine import nominal_code, Q_ZERO

NOTES = (24, 69, 120)


def draw33(rng):
    """A unit of the board's voice (sim/voice33.inc, channel33.inc)."""
    u = lambda lo, hi: float(rng.uniform(lo, hi))
    p = {}
    for i in range(1, 11):
        p['e_r%d' % i] = u(-0.01, 0.01)              # 1 % resistors
    p['e_c1'], p['e_c2'] = u(-0.05, 0.05), u(-0.05, 0.05)     # 5 % C0G
    for k in (1, 2, 3):                               # LM13700 VOS: 0.4 mV typ, 4 mV max
        p['vos%d' % k] = float(np.clip(rng.normal(0, 0.6e-3), -4e-3, 4e-3))
    p['int_vos1'], p['int_vos2'] = u(-1.6e-3, 1.6e-3), u(-1.6e-3, 1.6e-3)   # TLV9064 max
    p['sw_ron'] = u(6.0, 20.0)                        # 7.8 typ, 20 max
    p['sw_qinj'] = u(2.5e-12, 7.5e-12)                # 5 pC typ
    p['cmp_vos_l'], p['cmp_vos_b'] = u(-9e-3, 3e-3), u(-9e-3, 3e-3)     # STM32 comparator
    p['tc'] = u(0.0, 50.0)
    p['rail'] = u(3.2, 3.4)                           # the LDO's 3.3 V, 3 % either way
    p['e_vtop'] = u(-0.01, 0.01)                      # VTOP's divider
    p['e_rq'] = u(-0.01, 0.01)
    # Chris's converter: its current at CV = VREF is VREF / R1 through a matched pair (DMMT3906W, 2 mV:
    # 8 %), so 10 % either way; its scale is two 1 % resistors, 2 % either way
    p['ex_r1'] = 62e3 * (1 + u(-0.10, 0.10))
    p['ex_r11'] = 470.0 * (1 + u(-0.02, 0.02))
    return p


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
    tag, note, params = a[:3]
    level = a[3] if len(a) > 3 else (0.8 if bench.CORE33 else -0.8)
    f = rdco.midi_hz(note)
    try:
        h = bench.lock(note, nominal_code(f), Q_ZERO, iters=24, verbose=False,
                       code_l=int(round((bench.VREF + level) / bench.VREFP * 4096)), **params)
        last = h[-1]
        return dict(tag=tag, note=note, locked=bool(last['locked']), steps=len(h), thd=last['thd'],
                    thd20k=last['thd20k'], c1=float(last['ref']['c1']), c2=float(last['ref']['c2']),
                    lp_min=last['ref']['lp_min'], lp_max=last['ref']['lp_max'],
                    bp_min=last['ref']['bp_min'], bp_max=last['ref']['bp_max'], fund=float(last['fund']),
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
        if bench.CORE33:
            p = draw33(rng)
        else:
            p = draw(rng)
            p.update(converter_spread(rng))
        for n in NOTES:
            jobs.append(('unit %d' % (u + 1), n, p))
    rows = pmap(job, jobs)
    rep('1. %d units, every part drawn from its tolerance, three notes each, servo from nominal codes, level %s V' % (
        a.units, '+0.8' if bench.CORE33 else '-0.8'))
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
    if bench.CORE33:
        rep('')
        rep('The LM13700 offset walked to its limit on this core: evidence/offset33.py.')
        save('tolerance.json', dict(units=rows))
        return rep.close()

    rep('')
    rep('2. LM13700 input offset walked to its maximum, one amplifier at a time (A4, all else nominal).')
    rep('   An offset moves the centre a wave swings about by 57 mV per mV. The waves have 0.2 V of room')
    rep('   under them and 1.4 V over. lp is pinned to its reset level at one end of its swing, so the')
    rep('   other end moves by twice the shift; bp swings about its shifted centre.')
    rows2 = []
    for level in (0.8, -0.8, -0.65):
        rep('   level %+.2f V%s' % (level, '  (lp put on the BOTTOM of its swing)' if level < 0 else '  (lp put on the TOP of its swing)'))
        rep('   amplifier        VOS mV | locked  THD %   lp swing V       bp swing V     (the followers reach 0.02 to 3.28)')
        jobs = []
        for name, key in (('integrator 1', 'vos1'), ('integrator 2', 'vos2')):
            for v in (-4e-3, -2e-3, -1e-3, 1e-3, 2e-3, 4e-3):
                jobs.append(('%s %+.0f' % (name, 1e3 * v), 69, {key: v}, level))
        rr = pmap(job, jobs)
        for r in rr:
            r['level'] = level
            rep('   %-22s | %s   %6.3f   %.3f..%.3f   %.3f..%.3f' % (
                r['tag'], 'yes' if r['locked'] else 'no ', min(r['thd'], 99.999),
                r.get('lp_min', float('nan')), r.get('lp_max', float('nan')),
                r.get('bp_min', float('nan')), r.get('bp_max', float('nan'))))
        rows2 += rr
    rep('')
    rep('3. Both integrators at the 4 mV limit together, level -0.65 V (A4, all else nominal)')
    rep('   integrator 1, 2  VOS mV | locked  THD %   lp swing V       bp swing V')
    rows3 = pmap(job, [('%+.0f, %+.0f' % (1e3 * v1, 1e3 * v2), 69, dict(vos1=v1, vos2=v2), -0.65)
                       for v1 in (-4e-3, 4e-3) for v2 in (-4e-3, 4e-3)])
    for r in rows3:
        r['level'] = -0.65
        rep('   %-22s | %s   %6.3f   %.3f..%.3f   %.3f..%.3f' % (
            r['tag'], 'yes' if r['locked'] else 'no ', min(r['thd'], 99.999),
            r.get('lp_min', float('nan')), r.get('lp_max', float('nan')),
            r.get('bp_min', float('nan')), r.get('bp_max', float('nan'))))
    mv = lambda r: abs(list(r['params'].values())[0]) * 1e3
    good = lambda r: r['locked'] and r['thd'] < 1.0
    worst = lambda rr: max(r['thd'] if r['thd'] == r['thd'] else 99.0 for r in rr)
    top = [r for r in rows2 if r['level'] == 0.8]
    low = [r for r in rows2 if r['level'] == -0.8]
    low5 = [r for r in rows2 if r['level'] == -0.65]
    rep('')
    rep.check(all(good(r) for r in low if mv(r) <= 2.01),
              'level -0.8 V: holds to +-2 mV on either integrator (worst THD %.3f %%); typical is 0.4 mV' % worst([r for r in low if mv(r) <= 2.01]))
    rep.check(all(good(r) for r in low5),
              'level -0.65 V: holds across the whole +-4 mV on either integrator (worst THD %.3f %%)' % worst(low5))
    rep('NOT MET at level -0.8 V and the 4 mV limit: worst THD %.2f %% (integrator 2 at -4 mV: bp runs into the lower rail)' % worst(low))
    rep('   Lower than about 0.6 V the opposite corner goes: +4 mV on integrator 1 brings the centre to within 0.3 V of the')
    rep('   reset level, the wave is then smaller than the thresholds the servo sets from the level asked for, and it cannot measure.')
    bad3 = [r for r in rows3 if not good(r)]
    if bad3:
        say = lambda r: ('THD %.2f %%' % r['thd']) if r['thd'] < 100 else 'the servo loses the wave altogether'
        rep('NOT MET with both integrators at the 4 mV limit together, at -0.65 V: %d of the 4 corners fail' % len(bad3))
        for r in bad3:
            rep('   %s mV: %s' % (r['tag'], say(r)))
    else:
        rep.check(True, 'level -0.65 V: holds with both integrators at the 4 mV limit together, all four corners (worst THD %.3f %%)' % worst(rows3))
    rep('NOT MET at level +0.8 V beyond +-1 mV: worst THD %.2f %% (lp runs into the lower rail). Do not use the level above the centre.' % worst(top))
    save('tolerance.json', dict(units=rows, offsets=rows2, corners=rows3))
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
