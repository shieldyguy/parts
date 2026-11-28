#!/usr/bin/env python3
"""The reset switches' off-state leakage against the lowest notes.

At the bottom of the keyboard the integrators run on very little current
(about 90 nA of signal at note 0), so a leak out of an integrator capacitor
is a large push. It does not bend the sine (a steady push moves the centre
the pair turns about and the turn still closes), but it shifts the wave off
centre and, when large enough, into the supply rails.

The 74LVC1G3157's sheet gives the leakage only as a test limit: +-0.1 uA
"typical", +-0.2 uA maximum over -40 to 85 C. Real CMOS switches at room
temperature leak picoamps. This runs the low notes at a range of leakages so
it is plain where the design stops working.
"""
import sys
from common import *
import bench, rdco
from req1_sine import nominal_code, Q_ZERO

NOTES = (0, 12, 24, 36, 48)
LEAKS = (0.0, 100e-12, 1e-9, 10e-9, 100e-9, 200e-9)


def job(a):
    note, ilk = a
    try:
        h = bench.lock(note, nominal_code(rdco.midi_hz(note)), Q_ZERO, iters=14, verbose=False, sw_ilk=ilk)
        r = h[-1]
        return dict(note=note, ilk=ilk, locked=bool(r['locked']), thd=r['thd'], c1=float(r['ref']['c1']),
                    lo=r['ref']['lp_min'], hi=r['ref']['lp_max'], blo=r['ref']['bp_min'], bhi=r['ref']['bp_max'])
    except Exception as e:
        return dict(note=note, ilk=ilk, locked=False, thd=float('nan'), error=str(e)[-160:])


def main():
    rep = Report('leakage')
    rep('Reset switch leakage out of each integrator capacitor, low notes, servo from nominal codes')
    rep('(wave asked for: 0.224 V to 1.824 V, lp put on its level at the bottom; the followers reach 0.02 V to 3.28 V)')
    rows = pmap(job, [(n, l) for l in LEAKS for n in NOTES])
    rep('leakage     ' + ''.join('| note %-3d %7.2f Hz      ' % (n, rdco.midi_hz(n)) for n in NOTES))
    limit = {}
    for l in LEAKS:
        cells = []
        for n in NOTES:
            r = [x for x in rows if x['note'] == n and x['ilk'] == l][0]
            if r['thd'] != r['thd']:
                cells.append('| would not simulate      ')
                continue
            ok = r['locked'] and r['thd'] < 1.0
            if ok:
                limit[n] = l
            cells.append('| %s %.2f %% %.2f..%.2f V ' % ('ok ' if ok else 'NO ', r['thd'], r['lo'], r['hi']))
        rep('%7.1f nA  %s' % (l * 1e9, ''.join(cells)))
    rep('')
    for n in NOTES:
        rep('note %3d: sine under 1 %% up to %.1f nA of leakage' % (n, 1e9 * limit.get(n, 0.0)))
    rep.check(all(limit.get(n, 0) >= 1e-9 for n in NOTES), 'every note down to note 0 holds with 1 nA of switch leakage')
    worst_ok = min(limit.get(n, 0) for n in NOTES)
    rep('At the sheet\'s 0.2 uA limit: ' + ', '.join('note %d %s' % (n, 'holds' if limit.get(n, 0) >= 200e-9 else 'fails') for n in NOTES))
    save('leakage.json', rows)
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
