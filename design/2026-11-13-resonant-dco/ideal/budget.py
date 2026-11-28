#!/usr/bin/env python3
"""How wrong may the analog pair be before the reset is heard?

Sweeps the idealized resonant DCO (rdco.cir) and measures distortion of lp
against three things the real circuit will get wrong:
  detune   resonant frequency off from the one that fits a turn between resets
  damp     the ring not lossless (1/Q not zero, either sign)
  twin     the reset window as a share of the period, with fres = fevent and
           with fres raised so a whole turn fits in what the window leaves
Prints a table and the allowance that keeps each under 1 %.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import rdco

DECK = os.path.join(rdco.ROOT, 'ideal', 'rdco.cir')
F = 440.0
NPER, SKIP, M = 8, 4, 2048


def one(ratio=1.0, damp=0.0, twin=2e-6, fevent=F):
    T = 1.0 / fevent
    step = T / 20000
    ctl = """
set noaskquit
tran %g %g 0 %g uic
write budget.raw v(lp) v(bp)
quit
""" % (step, (SKIP + NPER + 0.5) * T, step)
    rdco.run(DECK, dict(fevent=fevent, ratio=ratio, damp=damp, twin=twin), ctl)
    raw = os.path.join(rdco.ROOT, 'ideal', 'budget.raw')
    d = rdco.read_raw(raw)
    os.unlink(raw)
    x = rdco.periods(d['time'], d['v(lp)'], SKIP * T, T, NPER, M)
    return rdco.thd(x, NPER) * 100, rdco.thd(x, NPER, F, 20e3) * 100


def main():
    rows = []
    print('detune of the resonant frequency from the pitch (damp 0, twin 2 us at 440 Hz)')
    print('  detune %   cents    THD %   THD % (to 20 kHz)')
    for e in (-2, -1.36, -1, -0.5, -0.2, 0, 0.2, 0.5, 1, 1.36, 2):
        a, b = one(ratio=1 + e / 100)
        rows.append(('detune', e, a))
        print('  %+7.2f  %+7.1f  %7.3f  %7.3f' % (e, rdco.cents(1 + e / 100, 1), a, b))
    print('damping left in the ring (frequency exact)')
    print('  1/Q %     THD %   THD % (to 20 kHz)')
    for dq in (-2, -1, -0.5, -0.2, 0, 0.2, 0.5, 1, 2):
        a, b = one(damp=dq / 100)
        rows.append(('damp', dq, a))
        print('  %+6.2f  %7.3f  %7.3f' % (dq, a, b))
    print('reset window as a share of the period (damp 0)')
    print('  twin/T %   THD %, fres = fevent   THD %, fres raised to fit a whole turn')
    for w in (0.1, 0.5, 1, 2, 4, 8):
        a, _ = one(twin=w / 100 / F)
        b, _ = one(twin=w / 100 / F, ratio=1 / (1 - w / 100))
        rows.append(('twin', w, a))
        print('  %6.2f   %7.3f                %7.3f' % (w, a, b))
    # slopes, from the +-0.5 % points
    kd = np.mean([r[2] for r in rows if r[0] == 'detune' and abs(r[1]) == 0.5]) / 0.5
    kq = np.mean([r[2] for r in rows if r[0] == 'damp' and abs(r[1]) == 0.5]) / 0.5
    print('slopes: THD = %.3f x detune, THD = %.3f x (1/Q)' % (kd, kq))
    print('  theory: 0.733 (2*sqrt(sum 1/(n^2-1)^2)) and 0.943 (sqrt(sum n^2/(n^2-1)^2))')
    print('1 %% THD is reached at detune +-%.2f %% (%.0f cents) or 1/Q +-%.2f %%' % (
        1 / kd, rdco.cents(1 + 0.01 / kd, 1), 1 / kq))


if __name__ == '__main__':
    main()
