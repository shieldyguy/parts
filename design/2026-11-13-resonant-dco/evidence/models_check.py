#!/usr/bin/env python3
"""The behavioural models in sim/models.lib against the datasheet numbers
they were written from. If a model drifts from its sheet, everything built on
it is wrong, so this runs first."""
import sys, subprocess, tempfile
import numpy as np
from common import *
import rdco

MODELS = os.path.join(ROOT, 'sim', 'models.lib')


def spice(body, control):
    deck = '* model check\n.include %s\n%s\n.control\nset noaskquit\n%s\nquit\n.endc\n.end\n' % (MODELS, body, control)
    with tempfile.NamedTemporaryFile('w', suffix='.cir', delete=False, dir=OUT) as f:
        f.write(deck)
    try:
        p = subprocess.run(['ngspice', '-b', f.name], capture_output=True, text=True, cwd=OUT)
    finally:
        os.unlink(f.name)
    return p.stdout + p.stderr


def main():
    rep = Report('models_check')
    rep('Behavioural models against their datasheets')

    # ---- TLV9064: open-loop gain crossing, phase there, slew rate
    out = spice('''VA vp 0 3.3
VI inp 0 DC 1.65 AC 1
* closed at DC through 1 GH, open for the AC sweep
LF out inn 1g
CF inn 0 1g
X1 inp inn out vp 0 TLV9064
RL out 0 1meg''', '''ac dec 200 1k 100meg
meas ac fu when vdb(out)=0
meas ac ph find vp(out) when vdb(out)=0''')
    fu = rdco.meas(out, 'fu')
    ph = np.degrees(rdco.meas(out, 'ph'))
    rep.check(8e6 < fu < 12e6, 'TLV9064 unity-gain crossing %.1f MHz (sheet: GBP 10 MHz)' % (fu / 1e6))
    rep.check(45 < 180 + ph < 65, 'TLV9064 phase margin %.0f deg (sheet: 55 deg)' % (180 + ph))
    out = spice('''VA vp 0 3.3
VI inp 0 PULSE(0.5 2.5 1u 1n 1n 5u 10u)
X1 inp out out vp 0 TLV9064
RL out 0 10k''', '''tran 2n 4u
meas tran t1 when v(out)=0.9 rise=1
meas tran t2 when v(out)=2.1 rise=1
meas tran tset when v(out)=2.498 rise=1''')
    sr = 1.2 / (rdco.meas(out, 't2') - rdco.meas(out, 't1')) / 1e6
    tset = rdco.meas(out, 'tset') - 1e-6
    rep.check(5.5 < sr < 7.5, 'TLV9064 slew rate %.1f V/us (sheet: 6.5 V/us)' % sr)
    rep.check(tset < 1e-6, 'TLV9064 2 V step to 0.1 %% in %.2f us (sheet: 0.5 us)' % (tset * 1e6))

    # ---- 74LVC1G3157: on resistance, charge injection (sheet's own test: 0.1 nF, source at 0 V)
    out = spice('''VA vcc 0 3.3
VS s 0 3.3
VZ z 0 1.0
X1 y1 y0 z s vcc 0 SW3157
RY0 y0 0 1g
IL y1 0 10m''', '''op
print v(y1)''')
    import re
    v = float(re.search(r'v\(y1\) = ([-+0-9.eE]+)', out).group(1))
    ron = (1.0 - v) / 10e-3
    rep.check(7 < ron < 9, '74LVC1G3157 on resistance %.1f ohm (sheet: 7.8 ohm typ at 3.3 V)' % ron)
    out = spice('''VA vcc 0 3.3
VS s 0 PULSE(3.3 0 100n 2n 2n 1 2)
VZ z 0 0
X1 y1 y0 z s vcc 0 SW3157
RY0 y0 0 1g
CL y1 0 0.1n
RL y1 0 1g
.ic v(y1)=0''', '''tran 0.1n 400n
meas tran dv find v(y1) at=300n''')
    q = rdco.meas(out, 'dv') * 0.1e-9
    # the model's own pin capacitance shares the charge with the 0.1 nF
    rep.check(4e-12 < abs(q) < 6e-12, '74LVC1G3157 charge injection %.1f pC into 0.1 nF (sheet: 5.0 pC, sign not given)' % (q * 1e12))
    out = spice('''VA vcc 0 3.3
VS s 0 PULSE(0 3.3 10n 1n 1n 50n 100n)
VZ z 0 2
X1 y1 y0 z s vcc 0 SW3157
RY0 y0 0 1g
RL y1 0 500''', '''tran 0.05n 100n
meas tran ton when v(y1)=1 rise=1
meas tran toff when v(y1)=1 fall=1''')
    ton, toff = rdco.meas(out, 'ton') - 10.5e-9, rdco.meas(out, 'toff') - 61.5e-9
    rep.check(1.8e-9 < ton < 7.6e-9, '74LVC1G3157 enable time %.1f ns (sheet: 4.0 typ, 1.8 to 7.6)' % (ton * 1e9))
    rep.check(1.7e-9 < toff < 5.3e-9, '74LVC1G3157 disable time %.1f ns (sheet: 3.6 typ, 1.7 to 5.3)' % (toff * 1e9))

    # ---- STM32G474 comparator: propagation delay for a 200 mV step with 100 mV overdrive
    out = spice('''VI inp 0 PULSE(0.9 1.1 10n 0.1n 0.1n 1 2)
VR inn 0 1.0
X1 inp inn out COMPG4 hys=0''', '''tran 0.05n 80n
meas tran td when v(out)=0.5 rise=1''')
    td = rdco.meas(out, 'td') - 10e-9
    rep.check(12e-9 < td < 31e-9, 'STM32G474 comparator delay %.1f ns (sheet: 16.7 typ, 31 max)' % (td * 1e9))

    # ---- TMUX1308 channel: charge injection (sheet's test: 100 pF, source at VDD/2)
    out = spice('''VA vdd 0 3.3
VE en 0 PULSE(3.3 0 100n 2n 2n 1 2)
VD d 0 1.65
X1 d s en vdd 0 MUXCH ilk=0
CL s 0 0.1n
RL s 0 1g
.ic v(s)=1.65''', '''tran 0.5n 600n
meas tran dv find v(s) at=500n''')
    qm = (rdco.meas(out, 'dv') - 1.65) * 0.1e-9
    rep.check(0.7e-12 < abs(qm) < 1.3e-12, 'TMUX1308 charge injection %.2f pC into 100 pF (sheet: -1 pC)' % (qm * 1e12))

    # ---- TMUX1308 channel: on resistance
    out = spice('''VA vdd 0 3.3
VE en 0 3.3
VD d 0 1.0
X1 d s en vdd 0 MUXCH ilk=0
IL s 0 0.5m''', '''op
print v(s)''')
    v = float(re.search(r'v\(s\) = ([-+0-9.eE]+)', out).group(1))
    rep.check(110 < (1.0 - v) / 0.5e-3 < 130, 'TMUX1308 on resistance %.0f ohm (sheet: 120 ohm typ at 3.3 V)' % ((1.0 - v) / 0.5e-3))
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
