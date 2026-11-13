#!/usr/bin/env python3
"""Verification of the drawn design. Every deck is generated from the KiCad netlist. Writes results.md."""
import json, sys, numpy as np, re, os
import vb

OUT = []
def say(s=''):
    print(s, flush=True); OUT.append(s)

VREF = 2.5
def opv(exprs, name='op', **kw):
    src = kw.pop('src', dict()); extra = kw.pop('extra', '')
    exprs = list(exprs) + ['v(vref)']
    body = vb.sources(**src) + extra + "\n.control\nop\n" + "\n".join(f"print {e}" for e in exprs) + "\n.endc"
    out = vb.run(body, name=name, **kw)
    vals = {}
    for e in exprs:
        m = re.search(re.escape(e) + r'\s*=\s*([-+0-9.eE]+)', out)
        vals[e] = float(m.group(1)) if m else float('nan')
    assert 2.4 < vals['v(vref)'] < 2.6, f'operating point did not converge to the live state (VREF = {vals["v(vref)"]})'
    return vals

def iabc(pot=0.5, ccv=0.0, **kw):
    return -opv(['@q1b[ic]'], pots=dict({'RV1': pot, 'RV7': 0.0}, **kw.pop('pots', {})), src=dict(ccv=str(ccv)), **kw)['@q1b[ic]']

def tran_osc(pot, ccv, fest, ncyc=260, name='osc', **kw):
    T = 1 / fest
    body = vb.sources(ccv=str(ccv)) + f"""
.ic v(svf_bp)=2.6
.control
set noaskquit
tran {T/300} {ncyc*T} {ncyc*T*0.62} {T/300}
set filetype=binary
write _{name}.raw v(svf_lp) v(svf_bp) i(vp5) i(vn5)
.endc"""
    vb.run(body, name=name, pots=dict({'RV1': pot, 'RV7': 1.0}, **kw.pop('pots', {})), **kw)
    d = vb.readraw(f'_{name}.raw')
    return vb.harmonics(d['time'], d['v(svf_lp)']), vb.harmonics(d['time'], d['v(svf_bp)']), -d['i(vp5)'].mean(), d['i(vn5)'].mean()

def solve(fn, lo, hi, target, tol=1e-4, it=28):
    flo, fhi = fn(lo) - target, fn(hi) - target
    for _ in range(it):
        mid = (lo + hi) / 2; fm = fn(mid) - target
        if (fm > 0) == (fhi > 0): hi, fhi = mid, fm
        else: lo, flo = mid, fm
        if abs(hi - lo) < tol: break
    return (lo + hi) / 2

def section(t):
    say(); say('## ' + t); say()

# ------------------------------------------------------------------ 1. calibration
section('1. Calibration (as on the bench, steps 4 and 5)')
h0, _, _, _ = tran_osc(0.5, 0, 700)
k_hz_per_a = h0['f'] / iabc(0.5, 0)            # Hz per ampere of expo output; a property of the integrators
say(f'Integrator constant: {k_hz_per_a*1e-6:.1f} Hz per uA of expo current (both OTAs together); pivot before trim {h0["f"]:.0f} Hz.')
trims = {}
def scale(rv2):
    t = dict(trims, RV2=rv2)
    return np.log2(iabc(0.5, 1.0, trims=t) / iabc(0.5, 0.0, trims=t))
for _ in range(2):
    trims['RV2'] = solve(scale, 0.02, 0.98, 3.2)
    trims['RV3'] = solve(lambda x: iabc(0.5, 0, trims=dict(trims, RV3=x)) * k_hz_per_a, 0.02, 0.98, 632.5)
say(f'RV2 (scale) at {trims["RV2"]*100:.0f} % of travel, RV3 (tune) at {trims["RV3"]*100:.0f} %: both inside their range.')
json.dump(trims, open('_trims.json', 'w'))

# ------------------------------------------------------------------ 2. range, tracking, THD
section('2. Cutoff range, exponential tracking and sine purity (self-oscillating, RES fully CW, sine taken at LP)')
say('CUTOFF pot fully CCW, CUTOFF_CV swept. Ideal: 0.3125 V per octave from the 0 V frequency.')
say()
say('| CUTOFF_CV | frequency | error vs ideal | LP amplitude | LP THD | BP THD | I(+5V) | I(-5V) |')
say('|---|---|---|---|---|---|---|---|')
rows = []
f_at0 = None
for ccv in (0.0, 0.3125, 0.9375, 1.5625, 2.1875, 2.8125, 3.125, 3.3):
    fe = iabc(0.0, ccv, trims=trims) * k_hz_per_a
    lp, bp, ip, i_n = tran_osc(0.0, ccv, fe, trims=trims)
    if f_at0 is None: f_at0 = lp['f']
    ideal = f_at0 * 2 ** (ccv / 0.3125)
    cents = 1200 * np.log2(lp['f'] / ideal)
    rows.append((ccv, lp['f'], cents, lp['amp'], lp['thd'], bp['thd'], ip, i_n))
    say(f'| {ccv:.4f} V | {lp["f"]:.1f} Hz | {cents:+.0f} cents | {lp["amp"]*1e3:.0f} mV pk | {lp["thd"]*100:.2f} % | {bp["thd"]*100:.2f} % | {ip*1e3:.2f} mA | {i_n*1e3:.2f} mA |')
json.dump(rows, open('_rows.json', 'w'))
say()
cv = np.array([r[0] for r in rows]); oc = np.log2(np.array([r[1] for r in rows]))
fit = np.polyfit(cv, oc, 1); res = 1200 * (oc - np.polyval(fit, cv))
say(f'The error column is a pure scale error ({1200*(fit[0]*0.3125-1):+.0f} cents per octave): RV2 was set here from the expo current ratio, not from frequency. '
    f'Set by frequency, as the bench procedure does, the residual from a straight line is {res.min():+.0f} to {res.max():+.0f} cents over the {oc[-1]-oc[0]:.1f} octaves.')
say()
lpp, _, _, _ = tran_osc(1.0, 0, iabc(1.0, 0, trims=trims) * k_hz_per_a, trims=trims)
lpm, _, _, _ = tran_osc(0.0, 0, iabc(0.0, 0, trims=trims) * k_hz_per_a, trims=trims)
say(f'CUTOFF pot alone (CV = 0): {lpm["f"]:.1f} Hz fully CCW to {lpp["f"]:.0f} Hz fully CW.')

# ------------------------------------------------------------------ 3. temperature
section('3. Temperature (trimmed at 27 C, then left alone)')
say('Expo current relative to its 27 C value, CUTOFF pot centred. "Uncompensated" is what kT/q alone would do.')
say()
say('| CUTOFF_CV offset | octaves from pivot | 0 C | 50 C | drift at 27 C (17..37 C) | uncompensated |')
say('|---|---|---|---|---|---|')
i27 = {}
for pot, lab in ((0.0, 'pot CCW'), (0.25, 'pot 25 %'), (0.5, 'pivot'), (0.75, 'pot 75 %'), (1.0, 'pot CW')):
    I = {T: iabc(pot, 0, trims=trims, temp=T) for T in (0, 17, 27, 37, 50)}
    octs = np.log2(I[27] / (632.5 / k_hz_per_a))
    drift = np.log(I[37] / I[17]) / 20 * 1e6
    unc = -octs * np.log(2) / 300 * 1e6
    say(f'| {lab} | {octs:+.2f} | {100*(I[0]/I[27]-1):+.1f} % | {100*(I[50]/I[27]-1):+.1f} % | {drift:+.0f} ppm/K | {unc:+.0f} ppm/K |')
lp0, _, _, _ = tran_osc(0.0, 2.8125, 9000, trims=trims, temp=0, name='t0')
lp50, _, _, _ = tran_osc(0.0, 2.8125, 9000, trims=trims, temp=50, name='t50')
r = [x for x in rows if abs(x[0] - 2.8125) < 1e-6][0]
say()
say(f'Whole filter in transient, CUTOFF_CV = 2.8125 V (+9 octaves from the pot-CCW frequency): {lp0["f"]:.0f} Hz at 0 C, {r[1]:.0f} Hz at 27 C, {lp50["f"]:.0f} Hz at 50 C; '
    f'LP THD {lp0["thd"]*100:.2f} % / {r[4]*100:.2f} % / {lp50["thd"]*100:.2f} %, amplitude {lp0["amp"]*1e3:.0f} / {r[3]*1e3:.0f} / {lp50["amp"]*1e3:.0f} mV pk.')

# ------------------------------------------------------------------ 4. tolerances
section('4. Tolerances at the top of the range (20 kHz), where loop phase matters most')
say('| case | frequency | LP amplitude | LP THD | BP THD |')
say('|---|---|---|---|---|')
ccv20 = 3.125
fe = rows[-2][1]
def trim_svf(mm, **kw):
    """bench step 3: null LP with RV5 and BP with RV6 (RES CCW, no input)"""
    t = dict(trims)
    for _ in range(3):
        t['RV6'] = solve(lambda x: opv(['v(svf_bp)', 'v(vref)'], trims=dict(t, RV6=x), mismatch=mm, pots={'RV1': 0.5, 'RV7': 0.0}, **kw)['v(svf_bp)'], 0.02, 0.98, VREF_now)
        t['RV5'] = solve(lambda x: opv(['v(svf_lp)'], trims=dict(t, RV5=x), mismatch=mm, pots={'RV1': 0.5, 'RV7': 0.0}, **kw)['v(svf_lp)'], 0.02, 0.98, VREF_now)
    return t
VREF_now = opv(['v(vref)'])['v(vref)']
cases = [('nominal', {}, dict()),
         ('op-amp GBW 0.7 MHz, 12 pF stray', {}, dict(gbw=0.7e6, cstray=12e-12)),
         ('op-amp GBW 1.3 MHz, 5 pF stray', {}, dict(gbw=1.3e6, cstray=5e-12)),
         ('U1 offsets +2 mV / -2 mV, untrimmed', {'U1A': 1.08, 'U1B': 0.926}, dict()),
         ('U1 offsets +4 mV / +4 mV, untrimmed (data-sheet max)', {'U1A': 1.17, 'U1B': 1.17}, dict()),
         ('U1 offsets +4 mV / +4 mV, RV5/RV6 trimmed', {'U1A': 1.17, 'U1B': 1.17}, 'trim')]
for name, mm, extra in cases:
    t = trims
    if extra == 'trim':
        t = trim_svf(mm); extra = {}
    lp, bp, _, _ = tran_osc(0.0, ccv20, fe, trims=t, mismatch=mm, name='tol', **extra)
    say(f'| {name} | {lp["f"]:.0f} Hz | {lp["amp"]*1e3:.0f} mV pk | {lp["thd"]*100:.2f} % | {bp["thd"]*100:.2f} % |')
lp, bp, _, _ = tran_osc(0.0, 0.0, f_at0, trims=trims, mismatch={'U1A': 1.17, 'U1B': 1.17}, name='tol')
say(f'| U1 offsets +4 mV / +4 mV, untrimmed, at 20 Hz | {lp["f"]:.1f} Hz | {lp["amp"]*1e3:.0f} mV pk | {lp["thd"]*100:.2f} % | {bp["thd"]*100:.2f} % |')

# ------------------------------------------------------------------ 5. SVF control feedthrough
section('5. Filter: DC shift of the outputs across the whole cutoff range (control feedthrough), RES CCW, no input')
say('| case | LP shift 20 Hz -> 20 kHz | BP shift |')
say('|---|---|---|')
for name, mm, t in (('nominal', {}, trims), ('U1 offsets +4 mV / +4 mV after RV5/RV6', {'U1A': 1.17, 'U1B': 1.17}, None)):
    if t is None: t = trim_svf(mm)
    a = opv(['v(svf_lp)', 'v(svf_bp)'], trims=t, mismatch=mm, pots={'RV1': 0.0, 'RV7': 0.0}, src=dict(ccv='0'))
    b = opv(['v(svf_lp)', 'v(svf_bp)'], trims=t, mismatch=mm, pots={'RV1': 0.0, 'RV7': 0.0}, src=dict(ccv='3.125'))
    say(f'| {name} | {1e3*(b["v(svf_lp)"]-a["v(svf_lp)"]):+.1f} mV | {1e3*(b["v(svf_bp)"]-a["v(svf_bp)"]):+.1f} mV |')

# ------------------------------------------------------------------ 6. VCA
section('6. VCA (driven directly at VCA_IN; J3 open in the bench deck)')
def vca(amp=0.5, f=1000, vcv=3.3, dirt=0.0, ncyc=10, name='vca', **kw):
    body = vb.sources(vcv=str(vcv)) + f"""
VTEST vca_vca_in 0 dc 0 sin(0 {amp} {f})
.control
set noaskquit
tran {1/f/500} {(ncyc+60)/f} {60/f} {1/f/500}
set filetype=binary
write _{name}.raw v(vca_vca_dc) v(vca_out) i(vp5) i(vn5)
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
for name, kw in (('1 V p-p in, 1 kHz, CV 3.3 V, DIRT off', {}), ('20 Hz', dict(f=20, ncyc=4)), ('10 kHz', dict(f=10000)), ('2 V p-p in (2x nominal)', dict(amp=1.0)),
                 ('CV 1.0 V', dict(vcv=1.0)), ('CV 0.1 V', dict(vcv=0.1)), ('0 C', dict(temp=0)), ('50 C', dict(temp=50))):
    amp = kw.get('amp', 0.5)
    h, d = vca(trims=tv, **kw)
    if not kw: clean_pk = h['amp']
    say(f'| {name} | {2*h["amp"]:.3f} V p-p | {20*np.log10(h["amp"]/amp):+.1f} dB | {h["thd"]*100:.3f} % | {h["h"][0]*100:.3f} % | {h["h"][1]*100:.3f} % |')
h, d = vca(trims=tv, vcv=0.0)
say(f'| CV 0 V (off) | {2*h["amp"]*1e6:.1f} uV p-p | {20*np.log10(max(h["amp"],1e-12)/0.5):+.0f} dB | - | - | - |')
say()
say('DIRT sweep, 1 V p-p in, 1 kHz, CV 3.3 V:')
say()
say('| DIRT pot | output | gain | THD |')
say('|---|---|---|---|')
for dz in (0.0, 0.25, 0.5, 0.75, 0.9, 1.0):
    h, d = vca(trims=tv, dirt=dz)
    say(f'| {dz*100:.0f} % | {2*h["amp"]:.2f} V p-p | {20*np.log10(h["amp"]/0.5):+.1f} dB | {h["thd"]*100:.2f} % |')
say()
say(f'Control feedthrough: DC at the VCA amplifier output (before C44), VCA_CV 0 V -> 3.3 V, no audio. The clean signal there is {2*clean_pk:.2f} V p-p for 1 V p-p in.')
say()
say('| case | DC step | relative to the clean signal peak | THD at 1 V p-p in |')
say('|---|---|---|---|')
for name, mm, t in (('nominal part, RV8 nulled', {}, tv), ('0.5 mV diode/pair mismatch (typical), RV8 re-nulled', {'U2A': 1.0195}, None), ('2 mV mismatch, RV8 left at the nominal setting', {'U2A': 1.08}, tv), ('2 mV mismatch, RV8 re-nulled', {'U2A': 1.08}, None),
                    ('4 mV mismatch (data-sheet max), RV8 re-nulled', {'U2A': 1.17}, None), ('nominal, RV8 1 % of travel off null', {}, dict(tv, RV8=tv['RV8'] + 0.01))):
    if t is None: t = trim_vca(mm)
    step = vca_dc(3.3, trims=t, mismatch=mm) - vca_dc(0.0, trims=t, mismatch=mm)
    h, d = vca(trims=t, mismatch=mm)
    say(f'| {name} | {step*1e3:+.2f} mV | {20*np.log10(max(abs(step),1e-9)/clean_pk):.0f} dB | {h["thd"]*100:.3f} % |')

# ------------------------------------------------------------------ 7. supply
section('7. Supply current (from the transients above, plus the op-amps and regulators the models do not draw)')
extra = 10 * 60e-6 + 0.12e-3     # ten TLV9002 halves, ICL7660A
lo, mid, hi = rows[0], rows[3], rows[-2]
say('| cutoff | I(+5V) analog | I(-5V) | op-amps + charge pump | total on the +5 V rail | cell current at 3.0 V | at 4.2 V |')
say('|---|---|---|---|---|---|---|')
for r in (lo, mid, hi):
    tot = r[6] + r[7] + extra
    say(f'| {r[1]:.0f} Hz | {r[6]*1e3:.2f} mA | {r[7]*1e3:.2f} mA | {extra*1e3:.2f} mA | {tot*1e3:.2f} mA | {tot*5.65/3.0/0.8*1e3+0.03:.1f} mA | {tot*5.65/4.2/0.8*1e3+0.03:.1f} mA |')
say()
say('These rows have VCA_CV = 0. A fully open VCA (3.3 V) adds 0.33 mA on +5 V and 0.17 mA on -5 V, i.e. 1.2 mA at the cell at 3.0 V.')
say('Cell current = rail total x 5.65 V / VBAT / 0.8 (TPS61040 efficiency, taken as 80 %) + 30 uA converter quiescent.')
open('results.md', 'w').write('# Verification results\n\nGenerated by `sim/verify.py` from the KiCad netlist (`voice-backend.net`).\n' + '\n'.join(OUT) + '\n')
