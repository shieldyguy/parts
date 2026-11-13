#!/usr/bin/env python3
"""One LiPo cell, 3.0 V to 4.2 V.

The cell feeds two things: an LP5907 3.3 V regulator for the microcontroller,
and an AP3012 boost converter that makes every analog rail. Nothing analog
runs from the cell directly, so what has to be shown is (1) that the boost
converter and the regulators stay in regulation from 3.0 V to 4.2 V with the
load the circuit actually draws, and (2) that the voice does not care where
in their tolerance the rails sit, or about the converter's ripple.

Part 1 is arithmetic on datasheet numbers: there is no model of the AP3012
in the library, and it is not simulated here.
Part 2 is simulation: the servo relocks the voice at the corners of the
rails' spread, and the converter's ripple is put on the rails to see whether
anything turns up between the harmonics.
"""
import math, sys
import numpy as np
from common import *
import bench, rdco
from req1_sine import nominal_code, Q_ZERO

# ---- datasheet numbers (parts/<MPN>/datasheet.pdf)
VFB = (1.17, 1.25, 1.33)        # AP3012 feedback voltage min/typ/max
FSW = (1.1e6, 1.5e6, 1.9e6)     # AP3012 switching frequency
ILIM = 0.5                      # AP3012 switch current limit, typ (no minimum on the sheet)
EFF = 0.75                      # AP3012 efficiency assumed (sheet: "up to 81 %")
L = 10e-6 * 0.8                 # FNR3015S100MT 10 uH -20 %
R1, R2 = 43e3, 10e3             # feedback divider
VD_BOOST = 0.45                 # B5819WS at 0.2 A
VD_PUMP = 0.35                  # BAT54WS at 20 mA
LDL_DROPOUT = 0.35              # LDL1117S33R at 1.2 A (far less at 40 mA)
LP_DROPOUT = 0.25               # LP5907 at 250 mA, max
R_FILT = 4.7                    # rail filter resistors

# ---- loads
I_OTA = 0.021                   # V+ to V-, eight voices on their top notes (sim/system.cir scaled to note 127)
I_OPAMP = 44 * 0.538e-3         # eleven TLV9064, 538 uA an amplifier typ
I_AVDD = I_OPAMP + 0.003        # plus switches, multiplexers, references
I_MCU = 0.045                   # STM32G474 at 170 MHz with DACs, comparators, op amp (datasheet run-mode table, rounded up)


def main():
    rep = Report('power')
    rep('One LiPo cell, 3.0 V to 4.2 V')
    rep('')
    rep('1. Arithmetic on datasheet numbers (the boost converter is not simulated)')
    rep('   loads: LM13700s %.0f mA from V+ to V-; 3.3 V analog rail %.0f mA; microcontroller %.0f mA' % (
        1e3 * I_OTA, 1e3 * I_AVDD, 1e3 * I_MCU))
    ok = True
    for name, vfb in zip(('min', 'typ', 'max'), VFB):
        vb = vfb * (1 + R1 / R2)
        vp = vb - R_FILT * I_OTA
        vn = -(vb + VD_BOOST - 0.3 - 2 * VD_PUMP) + R_FILT * I_OTA
        rep('   feedback %s (%.2f V): boost %.2f V -> V+ %.2f V, V- %.2f V, across the LM13700 %.2f V; 3.3 V regulator has %.2f V to spare' % (
            name, vfb, vb, vp, vn, vp - vn, vb - 3.3 - LDL_DROPOUT))
        ok = ok and (vp - vn) >= 9.5 and vb - 3.3 - LDL_DROPOUT > 0.5 and vb < 10
    rep.check(ok, 'LM13700 always has its 9.5 V minimum; the 3.3 V analog regulator always has headroom')
    vb = VFB[1] * (1 + R1 / R2)
    pout = vb * (I_OTA + I_AVDD) + (vb - 0.6) * I_OTA      # boost output plus what the pump takes off the switch node
    rep('   boost converter output power %.2f W' % pout)
    worst = 0.0
    for vbat in (3.0, 3.6, 4.2):
        iin = pout / EFF / vbat
        duty = 1 - vbat / (vb + VD_BOOST)
        ripple = vbat * duty / (L * FSW[0])
        ipk = iin + ripple / 2
        worst = max(worst, ipk)
        vdd = min(3.3, vbat - LP_DROPOUT)
        rep('   cell %.1f V: boost duty %.0f %%, inductor %.0f mA average, %.0f mA peak (limit %.0f mA typ); MCU supply %.2f V; cell current %.0f mA' % (
            vbat, 100 * duty, 1e3 * iin, 1e3 * ipk, 1e3 * ILIM, vdd, 1e3 * (iin + I_MCU)))
    rep.check(worst < 0.8 * ILIM, 'peak switch current %.0f mA is %.0f %% of the AP3012\'s typical limit, on a %.0f mA-saturation inductor' % (
        1e3 * worst, 100 * worst / ILIM, 920))
    rep.check(3.0 - LP_DROPOUT >= 2.4, 'at 3.0 V the MCU still has %.2f V: above the 2.4 V its 2.048 V reference needs, and its 2.0 V logic-high threshold into the 3.3 V switches is met' % (3.0 - LP_DROPOUT))

    rep('')
    rep('2. The voice at the corners of the rails (servo relocks; notes 36, 69, 120)')
    corners = [('nominal', 6.05, -5.5, 3.3), ('all low', 5.55, -5.0, 3.2), ('all high', 6.6, -6.1, 3.4),
               ('V+ low, V- high', 5.55, -6.1, 3.3), ('V+ high, V- low', 6.6, -5.0, 3.3)]
    rows = pmap(corner_job, [(c, n) for c in corners for n in (36, 69, 120)])
    rep('   rails                      V+     V-    3.3 V | THD % at lock, notes 36, 69, 120')
    for c in corners:
        rr = [r for r in rows if r['name'] == c[0]]
        rep('   %-24s %5.2f  %5.2f  %4.2f  | %s' % (c[0], c[1], c[2], c[3], '  '.join(
            ('%.3f' % r['thd']) + ('' if r['locked'] else '*') for r in rr)))
    rep.check(all(r['locked'] for r in rows) and max(r['thd'] for r in rows) < 1.0,
              'worst THD across the rail corners %.3f %%' % max(r['thd'] for r in rows))

    rep('')
    rep('3. Converter ripple: 50 mV peak at 1.5 MHz on both LM13700 supplies ahead of their filters, note 108')
    a = ripple_job(0.0)
    b = ripple_job(0.05)
    for name, r in (('no ripple', a), ('50 mV ripple', b)):
        rep('   %-13s largest line between harmonics below 20 kHz: %.0f dB; anywhere: %.0f dB at %.0f kHz; THD %.3f %%' % (
            name, r['inband_db'], r['worst_db'], r['worst_hz'] / 1e3, r['thd']))
    rep.check(b['inband_db'] < -90, 'with ripple, nothing between the harmonics below 20 kHz above %.0f dB' % b['inband_db'])
    rep('   (the ripple itself shows as a line near 1.5 MHz; it is not folded anywhere because nothing samples it)')
    save('power.json', dict(corners=rows, ripple=[a, b]))
    return rep.close()


def corner_job(a):
    (name, vp, vn, av), note = a
    h = bench.lock(note, nominal_code(rdco.midi_hz(note)), Q_ZERO, iters=14, verbose=False,
                   vpos=vp, vneg=vn, avdd=av)
    r = h[-1]
    return dict(name=name, note=note, locked=bool(r['locked']), thd=r['thd'])


def ripple_job(rip):
    note = 108
    h = bench.lock(note, nominal_code(rdco.midi_hz(note)), Q_ZERO, iters=10, verbose=False)
    period, pulse = bench.note_timer(note)
    T = period / bench.F_TIM
    nper, skip, m = 32, 8, 2048
    d = bench.run(period, pulse, h[-1]['code_f'], h[-1]['code_q'], bench.LEVEL_CODE, ncyc=skip + nper + 1, ppc=6000,
                  rip=rip, frip=1.5e6, tstep=min(T / 6000, 0.1e-6) if rip else T / 6000)
    x = rdco.periods(d['time'], d['v(lp)'], skip * T, T, nper, m)
    s = rdco.spectrum(x)
    k = np.arange(len(s))
    off = (k % nper != 0) & (k > 0) & (k < len(s) - 1)
    band = off & (k / (nper * T) < 20e3)
    i = k[off][np.argmax(s[off])]
    return dict(rip=rip, thd=rdco.thd(x, nper) * 100, worst_db=float(20 * np.log10(s[i] / s[nper])),
                worst_hz=float(i / (nper * T)), inband_db=float(20 * np.log10(s[band].max() / s[nper])))


if __name__ == '__main__':
    sys.exit(main())
