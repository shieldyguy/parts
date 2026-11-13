#!/usr/bin/env python3
"""The 2.8 V regulator on its own: start-up, line step 3.0 <-> 4.2 V, load step 2 <-> 5 mA. Values as on the Power sheet."""
import subprocess, numpy as np, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import vb
deck = """* 2.8 V regulator
.include models.lib
VBAT vbat 0 pwl(0 0 1m 3.0 20m 3.0 22m 4.2 40m 4.2 42m 3.0 80m 3.0 90m 2.85)
RK vbat ref 430
BREF ref 0 I = V(ref) > 2.5 ? (V(ref) - 2.5) * 5 : 0
CREF ref 0 100n
RT1 vcc tap 12k
RT2 tap 0 100k
RIN ref inn 10k
RF out x 100k
CF x inn 10n
XA tap inn out vbat 0 OPA
RG out g 1k
M1 vcc g vbat vbat PAO3401
CGS g vbat 1n
CGD g vcc 300p
CO vcc co 10u
RESR co 0 10m
RL vcc 0 1.4k
IL vcc 0 pulse(0 3m 55m 10u 10u 5m 10m)
.control
set noaskquit
tran 5u 95m 0 5u
set filetype=binary
write _reg.raw v(vcc) v(vbat) v(ref) v(out) i(vbat)
.endc
.end
"""
open(os.path.join(vb.HERE, '_reg.cir'), 'w').write(deck)
subprocess.run(['ngspice', '-b', '_reg.cir'], cwd=vb.HERE, capture_output=True)
d = vb.readraw('_reg.raw'); t = d['time'] * 1e3
fig, ax = plt.subplots(2, 1, figsize=(10, 5.5), sharex=True)
ax[0].plot(t, d['v(vbat)'], label='cell', color='#888'); ax[0].plot(t, d['v(vcc)'], label='VCC', color='#d62728'); ax[0].plot(t, d['v(ref)'], label='2.5 V reference', color='#1f77b4', lw=1)
ax[0].set_ylabel('V'); ax[0].legend(loc='lower right'); ax[0].grid(alpha=.3); ax[0].set_title('2.8 V regulator: start-up, cell 3.0 -> 4.2 -> 3.0 V in 2 ms, 2 -> 5 mA load step, cell sagging to 2.85 V')
sel = t > 5
ax[1].plot(t[sel], (d['v(vcc)'][sel] - 2.8) * 1e3, color='#d62728'); ax[1].set_ylabel('VCC - 2.800 V (mV)'); ax[1].set_xlabel('ms'); ax[1].grid(alpha=.3); ax[1].set_ylim(-30, 30)
plt.tight_layout(); plt.savefig(os.path.join(vb.HERE, '..', 'doc', '02_regulator.png'), dpi=110)
def at(ms): return np.interp(ms, t, d['v(vcc)'])
print(f"VCC at 3.0 V cell: {at(19):.4f} V; at 4.2 V: {at(39):.4f} V; 5 mA load: {at(59):.4f} V; cell at 2.85 V: {at(94):.4f} V")
print(f"cell current at 3.0 V, 2 mA load: {-np.interp(19,t,d['i(vbat)'])*1e3:.2f} mA; at 4.2 V: {-np.interp(39,t,d['i(vbat)'])*1e3:.2f} mA")
print(f"worst transient after line step: {1e3*np.abs(d['v(vcc)'][(t>20)&(t<50)]-2.8).max():.1f} mV; after load step: {1e3*np.abs(d['v(vcc)'][(t>55)&(t<75)]-2.8).max():.1f} mV")
