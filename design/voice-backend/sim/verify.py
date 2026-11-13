#!/usr/bin/env python3
"""Verification of the drawn design. Every deck is generated from the KiCad netlist, regulator included;
the only source is the cell. Writes results.md and the figures in ../doc/."""
import json, sys, numpy as np, re, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import vb

DOC = os.path.join(vb.HERE, '..', 'doc')
OUT = []
def say(s=''):
    print(s, flush=True); OUT.append(s)
def section(t):
    say(); say('## ' + t); say()

def opv(exprs, name='op', **kw):
    src = kw.pop('src', dict()); extra = kw.pop('extra', '')
    exprs = list(exprs) + ['v(vref)', 'v(vcc)']
    body = vb.sources(**src) + extra + "\n.control\nop\n" + "\n".join(f"print {e}" for e in exprs) + "\n.endc"
    out = vb.run(body, name=name, **kw)
    vals = {}
    for e in exprs:
        m = re.search(re.escape(e) + r'\s*=\s*([-+0-9.eE]+)', out)
        vals[e] = float(m.group(1)) if m else float('nan')
    assert 1.3 < vals['v(vref)'] < 1.5, f'operating point did not converge to the live state (VREF = {vals["v(vref)"]})'
    return vals

def iabc(pot=0.5, ccv=0.0, **kw):
    return -opv(['@q1b[ic]'], pots=dict({'RV1': pot, 'RV7': 0.0}, **kw.pop('pots', {})), src=dict(ccv=str(ccv)), **kw)['@q1b[ic]']

def tran_osc(pot, ccv, fest, ncyc=400, name='osc', keep=False, **kw):
    T = 1 / fest
    body = vb.sources(ccv=str(ccv)) + f"""
ISTART 0 svf_ain pulse(0 2u {T} {T/50} {T/50} {T/4} 1)
.control
set noaskquit
tran {T/300} {ncyc*T} {ncyc*T*0.7} {T/300}
set filetype=binary
write _{name}.raw v(svf_lp) v(svf_bp) i(vcell) v(vcc)
.endc"""
    vb.run(body, name=name, pots=dict({'RV1': pot, 'RV7': 1.0}, **kw.pop('pots', {})), **kw)
    d = vb.readraw(f'_{name}.raw')
    r = (vb.harmonics(d['time'], d['v(svf_lp)']), vb.harmonics(d['time'], d['v(svf_bp)']), -d['i(vcell)'].mean())
    return r + (d,) if keep else r

def solve(fn, lo, hi, target, tol=1e-4, it=28):
    fhi = fn(hi) - target
    for _ in range(it):
        mid = (lo + hi) / 2; fm = fn(mid) - target
        if (fm > 0) == (fhi > 0): hi, fhi = mid, fm
        else: lo = mid
        if abs(hi - lo) < tol: break
    return (lo + hi) / 2

VPO = 1 / 3.0          # volts per octave at CUTOFF_CV (R23 = 180k)

# ------------------------------------------------------------------ 0. rails
section('0. Operating point from the cell')
say('| cell | VCC | VREF | cell current (cutoff at pivot, VCA closed; op-amp supply current not modelled) |')
say('|---|---|---|---|')
for vbat in (3.0, 3.6, 4.2):
    v = opv(['i(vcell)'], vbat=vbat)
    say(f'| {vbat:.1f} V | {v["v(vcc)"]:.4f} V | {v["v(vref)"]:.4f} V | {-v["i(vcell)"]*1e3:.2f} mA |')

# ------------------------------------------------------------------ 1. calibration
section('1. Calibration (as on the bench, steps 2, 4 and 5)')
def vb_err(x):
    v = opv(['v(cutoff_cv_vb)'], trims={'RV4': x}, jumpers={'JP1': False, 'JP2': False})
    return v['v(cutoff_cv_vb)'] - v['v(vref)']
rv4 = solve(lambda x: -vb_err(x), 0.02, 0.98, 0.0)
say(f'Step 2: JP1/JP2 open, RV4 (COMP NULL) set for VB = VREF: {rv4*100:.0f} % of travel, residual {vb_err(rv4)*1e6:+.0f} uV.')
BASE = {'RV4': rv4}
h0, _, _ = tran_osc(0.5, 0, 600, trims=BASE)
k_hz_per_a = h0['f'] / iabc(0.5, 0, trims=BASE)
say(f'Integrator constant: {k_hz_per_a*1e-6:.1f} Hz per uA of expo current (both OTAs together); pivot before trim {h0["f"]:.0f} Hz.')
trims = dict(BASE)
def scale(rv2):
    t = dict(trims, RV2=rv2)
    return np.log2(iabc(0.5, 1.0, trims=t) / iabc(0.5, 0.0, trims=t))
for _ in range(2):
    trims['RV2'] = solve(scale, 0.02, 0.98, 1 / VPO)
    trims['RV3'] = solve(lambda x: iabc(0.5, 0, trims=dict(trims, RV3=x)) * k_hz_per_a, 0.02, 0.98, 632.5)
say(f'RV2 (scale) at {trims["RV2"]*100:.0f} % of travel, RV3 (tune) at {trims["RV3"]*100:.0f} %: both inside their range.')
json.dump(trims, open('_trims.json', 'w'))

# ------------------------------------------------------------------ 2. range, tracking, THD
section('2. Cutoff range, exponential tracking and sine purity (self-oscillating, RES fully CW, sine taken at LP)')
say(f'CUTOFF pot fully CCW, CUTOFF_CV swept. Ideal: {VPO:.3f} V per octave from the 0 V frequency.')
say()
say('| CUTOFF_CV | frequency | LP amplitude | LP THD | BP THD | cell current |')
say('|---|---|---|---|---|---|')
rows = []; waves = {}
for ccv in (0.0, 1/3, 1.0, 5/3, 7/3, 3.0, 3.3):
    fe = iabc(0.0, ccv, trims=trims) * k_hz_per_a
    lp, bp, ic, d = tran_osc(0.0, ccv, fe, trims=trims, keep=True)
    rows.append((ccv, lp['f'], lp['amp'], lp['thd'], bp['thd'], ic))
    waves[ccv] = (d['time'], d['v(svf_lp)'], d['v(svf_bp)'], lp)
    say(f'| {ccv:.3f} V | {lp["f"]:.1f} Hz | {lp["amp"]*1e3:.0f} mV pk | {lp["thd"]*100:.2f} % | {bp["thd"]*100:.2f} % | {ic*1e3:.2f} mA |')
cv = np.array([r[0] for r in rows]); oc = np.log2(np.array([r[1] for r in rows]))
fit = np.polyfit(cv, oc, 1); res = 1200 * (oc - np.polyval(fit, cv))
say()
say(f'Slope {1/fit[0]:.4f} V per octave (RV2 was set from the expo current ratio; on the bench it is set by frequency). '
    f'Residual from a straight line: {res.min():+.0f} to {res.max():+.0f} cents over {oc[-1]-oc[0]:.1f} octaves.')
lpp, _, _ = tran_osc(1.0, 0, iabc(1.0, 0, trims=trims) * k_hz_per_a, trims=trims)
say(f'CUTOFF pot alone (CV = 0): {rows[0][1]:.1f} Hz fully CCW to {lpp["f"]:.0f} Hz fully CW.')
# figure: waveforms and spectra
fig, ax = plt.subplots(2, 3, figsize=(13, 6))
for k, ccv in enumerate((0.0, 5/3, 3.0)):
    t, lpw, bpw, h = waves[ccv]; n = int(3 / h['f'] / (t[1] - t[0])); tt = (t[:n] - t[0]) * h['f']
    ax[0, k].plot(tt, lpw[:n], label='LP', color='#d62728'); ax[0, k].plot(tt, bpw[:n], label='BP', color='#1f77b4', lw=1)
    ax[0, k].set_title(f'{h["f"]:.1f} Hz   LP THD {h["thd"]*100:.2f} %'); ax[0, k].set_xlabel('periods'); ax[0, k].grid(alpha=.3); ax[0, k].set_ylim(1.1, 1.7)
    tu = np.linspace(t[0], t[-1], 1 << 15); x = np.interp(tu, t, lpw); x = (x - x.mean()) * np.blackman(len(x)); sp = np.abs(np.fft.rfft(x)); sp /= sp.max()
    fr = np.fft.rfftfreq(len(x), tu[1] - tu[0]) / h['f']
    ax[1, k].semilogy(fr, sp, color='#d62728'); ax[1, k].set_xlim(0, 8); ax[1, k].set_ylim(1e-5, 2); ax[1, k].set_xlabel('harmonic number'); ax[1, k].grid(alpha=.3)
ax[0, 0].set_ylabel('V'); ax[0, 0].legend(); ax[1, 0].set_ylabel('LP spectrum (relative)')
fig.suptitle('Self-oscillation at the bottom, middle and top of the range (transistor-level, from the drawn netlist)')
plt.tight_layout(); plt.savefig(os.path.join(DOC, '03_self_oscillation.png'), dpi=110); plt.close()
fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
ax[0].semilogy(cv, [r[1] for r in rows], 'o-', color='#d62728'); ax[0].set_xlabel('CUTOFF_CV (V)'); ax[0].set_ylabel('Hz'); ax[0].set_title('cutoff vs control voltage'); ax[0].grid(alpha=.3, which='both')
ax[1].plot(oc - oc[0], res, 'o-', color='#1f77b4'); ax[1].set_xlabel('octaves above the lowest note'); ax[1].set_ylabel('cents'); ax[1].set_title('deviation from a straight exponential'); ax[1].grid(alpha=.3); ax[1].set_ylim(-25, 25)
ax[2].plot(oc - oc[0], [r[3] * 100 for r in rows], 'o-', label='LP', color='#d62728'); ax[2].plot(oc - oc[0], [r[4] * 100 for r in rows], 'o-', label='BP', color='#1f77b4')
ax[2].axhline(1.0, color='k', ls='--', lw=1); ax[2].set_ylim(0, 1.2); ax[2].set_xlabel('octaves above the lowest note'); ax[2].set_ylabel('THD %'); ax[2].set_title('sine purity (spec: 1 %)'); ax[2].legend(); ax[2].grid(alpha=.3)
plt.tight_layout(); plt.savefig(os.path.join(DOC, '04_tracking_thd.png'), dpi=110); plt.close()

# ------------------------------------------------------------------ 3. cell voltage
section('3. Cell voltage (nothing re-trimmed)')
say('| cell | VCC | frequency at CUTOFF_CV = 1.667 V | LP amplitude | LP THD | frequency at 3.0 V CV | LP THD |')
say('|---|---|---|---|---|---|---|')
cellrows = []
for vbat in (3.0, 3.3, 3.6, 3.9, 4.2):
    a, _, _, d = tran_osc(0.0, 5/3, rows[3][1], trims=trims, vbat=vbat, keep=True, name='cell')
    b, _, _ = tran_osc(0.0, 3.0, rows[5][1], trims=trims, vbat=vbat, name='cell')
    cellrows.append((vbat, a['f'], a['thd'], b['f'], b['thd'], d['v(vcc)'].mean()))
    say(f'| {vbat:.1f} V | {d["v(vcc)"].mean():.4f} V | {a["f"]:.2f} Hz | {a["amp"]*1e3:.0f} mV pk | {a["thd"]*100:.2f} % | {b["f"]:.0f} Hz | {b["thd"]*100:.2f} % |')

# ------------------------------------------------------------------ 4. temperature
section('4. Temperature (trimmed at 27 C, then left alone)')
say('Expo current relative to its 27 C value, CUTOFF pot swept. "Uncompensated" is what kT/q alone would do.')
say()
say('| CUTOFF pot | octaves from pivot | 0 C | 50 C | drift at 27 C (17..37 C) | uncompensated |')
say('|---|---|---|---|---|---|')
temps = (0, 10, 17, 27, 37, 50); tc = {}
for pot, lab in ((0.0, 'CCW'), (0.25, '25 %'), (0.5, 'centre (pivot)'), (0.75, '75 %'), (1.0, 'CW')):
    I = {T: iabc(pot, 0, trims=trims, temp=T) for T in temps}
    octs = np.log2(I[27] / (632.5 / k_hz_per_a)); tc[lab] = (octs, [100 * (I[T] / I[27] - 1) for T in temps])
    drift = np.log(I[37] / I[17]) / 20 * 1e6; unc = -octs * np.log(2) / 300 * 1e6
    say(f'| {lab} | {octs:+.2f} | {100*(I[0]/I[27]-1):+.1f} % | {100*(I[50]/I[27]-1):+.1f} % | {drift:+.0f} ppm/K | {unc:+.0f} ppm/K |')
lp0, _, _ = tran_osc(0.0, 3.0, rows[5][1], trims=trims, temp=0, name='t0')
lp50, _, _ = tran_osc(0.0, 3.0, rows[5][1], trims=trims, temp=50, name='t50')
r = rows[5]
say()
say(f'Whole filter in transient at CUTOFF_CV = 3.0 V: {lp0["f"]:.0f} Hz at 0 C, {r[1]:.0f} Hz at 27 C, {lp50["f"]:.0f} Hz at 50 C; '
    f'LP THD {lp0["thd"]*100:.2f} % / {r[3]*100:.2f} % / {lp50["thd"]*100:.2f} %, amplitude {lp0["amp"]*1e3:.0f} / {r[2]*1e3:.0f} / {lp50["amp"]*1e3:.0f} mV pk.')
fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
for lab, (octs, dev) in tc.items():
    ax[0].plot(temps, dev, 'o-', label=f'{octs:+.1f} oct')
    ax[1].plot(temps, [100 * (np.exp(-octs * np.log(2) * (300.15 / (273.15 + T) - 1)) - 1) for T in temps], 'o-', label=f'{octs:+.1f} oct')
for a, tt in zip(ax, ('with the multiplier (this design)', 'uncompensated expo pair, for scale')):
    a.set_xlabel('temperature (C)'); a.set_ylabel('cutoff error (%)'); a.set_title(tt); a.grid(alpha=.3); a.set_ylim(-35, 35); a.legend(title='from pivot', fontsize=8)
plt.tight_layout(); plt.savefig(os.path.join(DOC, '05_temperature.png'), dpi=110); plt.close()

# ------------------------------------------------------------------ 5. tolerances
section('5. Tolerances at the top of the range, where loop phase and headroom matter most')
say('| case | frequency | LP amplitude | LP THD | BP THD |')
say('|---|---|---|---|---|')
fe = rows[5][1]
VREF_now = opv([])['v(vref)']
def trim_svf(mm, **kw):
    t = dict(trims)
    for _ in range(3):
        t['RV6'] = solve(lambda x: opv(['v(svf_bp)'], trims=dict(t, RV6=x), mismatch=mm, pots={'RV1': 0.5, 'RV7': 0.0}, **kw)['v(svf_bp)'], 0.02, 0.98, VREF_now)
        t['RV5'] = solve(lambda x: opv(['v(svf_lp)'], trims=dict(t, RV5=x), mismatch=mm, pots={'RV1': 0.5, 'RV7': 0.0}, **kw)['v(svf_lp)'], 0.02, 0.98, VREF_now)
    return t
t_nom = trim_svf({})
cases = [('nominal, RV5/RV6 at their default', {}, trims, {}), ('nominal, RV5/RV6 nulled', {}, t_nom, {}),
         ('op-amp GBW 0.7 MHz, 12 pF stray', {}, t_nom, dict(gbw=0.7e6, cstray=12e-12)),
         ('op-amp GBW 1.3 MHz, 5 pF stray', {}, t_nom, dict(gbw=1.3e6, cstray=5e-12)),
         ('U1 offsets +2 mV / -2 mV, untrimmed', {'U1A': 1.08, 'U1B': 0.926}, t_nom, {}),
         ('U1 offsets +4 mV / +4 mV, untrimmed (data-sheet max)', {'U1A': 1.17, 'U1B': 1.17}, t_nom, {}),
         ('U1 offsets +4 mV / +4 mV, RV5/RV6 nulled', {'U1A': 1.17, 'U1B': 1.17}, 'trim', {})]
for name, mm, t, extra in cases:
    if t == 'trim': t = trim_svf(mm)
    lp, bp, _ = tran_osc(0.0, 3.0, fe, trims=t, mismatch=mm, name='tol', **extra)
    say(f'| {name} | {lp["f"]:.0f} Hz | {lp["amp"]*1e3:.0f} mV pk | {lp["thd"]*100:.2f} % | {bp["thd"]*100:.2f} % |')
lp, bp, _ = tran_osc(0.0, 0.0, rows[0][1], trims=t_nom, mismatch={'U1A': 1.17, 'U1B': 1.17}, name='tol')
say(f'| U1 offsets +4 mV / +4 mV, untrimmed, lowest note | {lp["f"]:.1f} Hz | {lp["amp"]*1e3:.0f} mV pk | {lp["thd"]*100:.2f} % | {bp["thd"]*100:.2f} % |')
say()
say('Filter control feedthrough (DC shift of the outputs across the whole cutoff range, RES CCW, no input):')
a = opv(['v(svf_lp)', 'v(svf_bp)'], trims=t_nom, pots={'RV1': 0.0, 'RV7': 0.0}, src=dict(ccv='0'))
b = opv(['v(svf_lp)', 'v(svf_bp)'], trims=t_nom, pots={'RV1': 0.0, 'RV7': 0.0}, src=dict(ccv='3.0'))
say(f'LP {1e3*(b["v(svf_lp)"]-a["v(svf_lp)"]):+.1f} mV, BP {1e3*(b["v(svf_bp)"]-a["v(svf_bp)"]):+.1f} mV.')

# ------------------------------------------------------------------ 6. VCA
section('6. VCA (driven directly at VCA_IN; J3 open in the bench deck). Nominal input 0.3 V p-p, the level the filter delivers')
def vca(amp=0.15, f=1000, vcv=3.3, dirt=0.0, ncyc=10, name='vca', keep=False, **kw):
    body = vb.sources(vcv=str(vcv)) + f"""
VTEST vca_vca_in 0 dc 0 sin(0 {amp} {f})
.control
set noaskquit
tran {1/f/500} {(ncyc+60)/f} {60/f} {1/f/500}
set filetype=binary
write _{name}.raw v(vca_vca_dc) v(vca_out) v(vca_vca_in) i(vcell)
.endc"""
    vb.run(body, name=name, source='EXT', pots=dict({'RV1': 0.5, 'RV7': 0.0, 'RV9': dirt}), **kw)
    d = vb.readraw(f'_{name}.raw')
    return vb.harmonics(d['time'], d['v(vca_vca_dc)']), d
def vca_dc(vcv, **kw):
    return opv(['v(vca_vca_dc)'], src=dict(vcv=str(vcv)), source='EXT', extra='\nVTEST vca_vca_in 0 0\n', **kw)['v(vca_vca_dc)']
def trim_vca(mm):
    return dict(trims, RV8=solve(lambda x: vca_dc(3.3, trims=dict(trims, RV8=x), mismatch=mm) - vca_dc(0, trims=dict(trims, RV8=x), mismatch=mm), 0.02, 0.98, 0.0, tol=2e-4))
tv = trim_vca({})
say(f'RV8 nulled for the nominal part at {tv["RV8"]*100:.0f} % of travel.')
say()
say('| condition | output | gain | THD | 2nd | 3rd |')
say('|---|---|---|---|---|---|')
clean_pk = None
for name, kw in (('0.3 V p-p in, 1 kHz, CV 3.3 V, DIRT off', {}), ('20 Hz', dict(f=20, ncyc=4)), ('10 kHz', dict(f=10000)), ('0.6 V p-p in (2x nominal)', dict(amp=0.3)),
                 ('CV 1.0 V', dict(vcv=1.0)), ('CV 0.1 V', dict(vcv=0.1)), ('0 C', dict(temp=0)), ('50 C', dict(temp=50)), ('cell 3.0 V', dict(vbat=3.0)), ('cell 4.2 V', dict(vbat=4.2))):
    amp = kw.get('amp', 0.15)
    h, d = vca(trims=tv, **kw)
    if clean_pk is None: clean_pk = h['amp']
    say(f'| {name} | {2*h["amp"]:.3f} V p-p | {20*np.log10(h["amp"]/amp):+.1f} dB | {h["thd"]*100:.3f} % | {h["h"][0]*100:.3f} % | {h["h"][1]*100:.3f} % |')
h, d = vca(trims=tv, vcv=0.0)
say(f'| CV 0 V (off) | {2*h["amp"]*1e6:.1f} uV p-p | {20*np.log10(max(h["amp"],1e-12)/0.15):+.0f} dB | - | - | - |')
say()
say('DIRT sweep, 0.3 V p-p in, 1 kHz, CV 3.3 V:')
say()
say('| DIRT pot | output | gain | THD |')
say('|---|---|---|---|')
dirt = []; dw = {}
for dz in (0.0, 0.25, 0.5, 0.75, 0.9, 1.0):
    h, d = vca(trims=tv, dirt=dz); dirt.append((dz, h['amp'], h['thd'])); dw[dz] = (d['time'], d['v(vca_vca_dc)'], d['v(vca_vca_in)'])
    say(f'| {dz*100:.0f} % | {2*h["amp"]:.2f} V p-p | {20*np.log10(h["amp"]/0.15):+.1f} dB | {h["thd"]*100:.2f} % |')
h2, d2 = vca(trims=tv, dirt=1.0, amp=0.3)
say(f'| 100 %, 0.6 V p-p in | {2*h2["amp"]:.2f} V p-p | {20*np.log10(h2["amp"]/0.3):+.1f} dB | {h2["thd"]*100:.2f} % |')
fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
for dz, c in ((0.0, '#1f77b4'), (0.5, '#2ca02c'), (0.9, '#ff7f0e'), (1.0, '#d62728')):
    t, vo, vi = dw[dz]; n = int(2e-3 / (t[1] - t[0])); ax[0].plot((t[:n] - t[0]) * 1e3, vo[:n] - vo.mean(), color=c, label=f'DIRT {dz*100:.0f} %')
    ax[1].plot(vi[:n], vo[:n] - vo.mean(), color=c, lw=1)
ax[0].set_xlabel('ms'); ax[0].set_ylabel('VCA output (V, DC removed)'); ax[0].legend(fontsize=8); ax[0].grid(alpha=.3); ax[0].set_title('1 kHz, 0.3 V p-p in')
ax[1].set_xlabel('input (V)'); ax[1].set_ylabel('output (V)'); ax[1].grid(alpha=.3); ax[1].set_title('transfer curve: linear to tanh')
ax[2].semilogy([x[0] * 100 for x in dirt], [x[2] * 100 for x in dirt], 'o-', color='#d62728'); ax[2].axhline(0.1, color='k', ls='--', lw=1)
ax[2].set_xlabel('DIRT pot (%)'); ax[2].set_ylabel('THD %'); ax[2].grid(alpha=.3, which='both'); ax[2].set_title('distortion vs DIRT (spec clean: 0.1 %)')
plt.tight_layout(); plt.savefig(os.path.join(DOC, '06_vca_dirt.png'), dpi=110); plt.close()
say()
say(f'Control feedthrough: DC at the VCA amplifier output (before C44), VCA_CV 0 V -> 3.3 V, no audio. The clean signal there is {2*clean_pk:.2f} V p-p for 0.3 V p-p in.')
say()
say('| case | DC step | relative to the clean signal peak | THD at 0.3 V p-p in |')
say('|---|---|---|---|')
for name, mm, t in (('nominal part, RV8 nulled', {}, tv), ('0.5 mV diode/pair mismatch (typical), RV8 re-nulled', {'U2A': 1.0195}, None), ('2 mV mismatch, RV8 left at the nominal setting', {'U2A': 1.08}, tv),
                    ('2 mV mismatch, RV8 re-nulled', {'U2A': 1.08}, None), ('4 mV mismatch (data-sheet max), RV8 re-nulled', {'U2A': 1.17}, None), ('nominal, RV8 1 % of travel off null', {}, dict(tv, RV8=tv['RV8'] + 0.01))):
    if t is None: t = trim_vca(mm)
    step = vca_dc(3.3, trims=t, mismatch=mm) - vca_dc(0.0, trims=t, mismatch=mm)
    h, d = vca(trims=t, mismatch=mm)
    say(f'| {name} | {step*1e3:+.2f} mV | {20*np.log10(max(abs(step),1e-9)/clean_pk):.0f} dB | {h["thd"]*100:.3f} % |')

# ------------------------------------------------------------------ 7. supply
section('7. Cell current')
opamps = 12 * 60e-6
say(f'Simulated cell current plus {opamps*1e3:.2f} mA for the twelve TLV9002 halves (60 uA each, not drawn by the op-amp model).')
say()
say('| condition | 3.0 V cell | 3.6 V | 4.2 V |')
say('|---|---|---|---|')
for name, ccv, vcv in (('cutoff 630 Hz, VCA closed', 5/3, 0), ('cutoff 630 Hz, VCA open', 5/3, 3.3), ('cutoff 20 kHz, VCA open (worst case)', 3.0, 3.3)):
    cur = [(-opv(['i(vcell)'], trims=trims, vbat=vb_, pots={'RV1': 0.0, 'RV7': 0.0}, src=dict(ccv=str(ccv), vcv=str(vcv)))['i(vcell)'] + opamps) * 1e3 for vb_ in (3.0, 3.6, 4.2)]
    say(f'| {name} | {cur[0]:.2f} mA | {cur[1]:.2f} mA | {cur[2]:.2f} mA |')
say()
say('The rise with cell voltage is the 2.5 V reference: (VBAT - 2.5 V) / 430 ohm. The load on VCC itself does not change.')
open('results.md', 'w').write('# Verification results\n\nGenerated by `sim/verify.py` from the KiCad netlist (`voice-backend.net`), regulator included.\n' + '\n'.join(OUT) + '\n')
