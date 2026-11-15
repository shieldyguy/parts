#!/usr/bin/env python3
"""Benches on docs/voice-backend.txt. A stand-in for tools' `sim` (which needs sch): same models, same circuit file.
Writes results.md and the figures in ../doc/."""
import os, re, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import bench, vb
DOC = os.path.join(vb.HERE, '..', 'doc'); OUT = []
def say(s=''):
    print(s, flush=True); OUT.append(s)

say('## 1. Rails and references from the cell\n')
say('| cell | VCC | REF | VREF | cell current, cutoff mid, VCA closed | worst case: VCA open, pot at the top, CUTOFF_CV 3.3 V |')
say('|---|---|---|---|---|---|')
OPA = 6 * 60e-6
for vbat in (3.0, 3.6, 4.2):
    v = bench.op(['v(vcc)', 'v(ref)', 'v(vref)', 'i(vcell)'], vbat=vbat)
    w = bench.op(['i(vcell)'], vbat=vbat, v='3.3', c='3.3', pots={'RV1': 1.0})
    say(f'| {vbat:.1f} V | {v[0]:.3f} V | {v[1]:.4f} V | {v[2]:.4f} V | {(-v[3]+OPA)*1e3:.2f} mA | {(-w[0]+OPA)*1e3:.2f} mA |')
say('\nCell current includes 0.36 mA for the six TLV9002 halves, which the op-amp model does not draw. Most of the rest is the CJ431: (VBAT - 2.5 V) / 360 ohm. In the worst-case column the expo transistor is saturated at about 2 mA, far past the audio band.')

say('\n## 2. Cutoff range and self-oscillation (RES fully up, sine at LP)\n')
say('| CUTOFF pot | CUTOFF_CV | frequency | LP amplitude | LP THD | BP THD |')
say('|---|---|---|---|---|---|')
rows = []; waves = {}
i_per_hz = None
for pot, ccv in ((0.0, 0), (0.1, 0), (0.2, 0), (0.35, 0), (0.5, 0), (0.65, 0), (0.8, 0), (0.93, 0), (1.0, 0), (0.1, 1.0), (0.1, 2.0), (0.1, 3.3)):
    ia = -bench.op(['@q6[ic]'], pots={'RV1': pot}, c=str(ccv))[0]
    fe = ia * (i_per_hz or 140e6)
    lp, bp, ic, d = bench.osc(pot, fe, ccv=ccv, ncyc=350, keep=True)
    i_per_hz = i_per_hz or lp['f'] / ia
    rows.append((pot, ccv, lp['f'], lp['amp'], lp['thd'], bp['thd'], ia)); waves[(pot, ccv)] = (d['time'], d['v(lp)'], d['v(bp)'], lp)
    say(f'| {pot*100:.0f} % | {ccv:.1f} V | {lp["f"]:.1f} Hz | {lp["amp"]*1e3:.0f} mV pk | {lp["thd"]*100:.2f} % | {bp["thd"]*100:.2f} % |')
potrows = [r for r in rows if r[1] == 0]
oc = np.log2([r[2] for r in potrows]); pp = np.array([r[0] for r in potrows]); fit = np.polyfit(pp[1:-1], oc[1:-1], 1)
p20 = np.interp(np.log2(20), oc, pp); p20k = np.interp(np.log2(20e3), oc, pp)
say(f'\nThe pot spans {oc[-1]-oc[0]:.1f} octaves, {potrows[0][2]:.0f} Hz to {potrows[-1][2]/1e3:.0f} kHz; 20 Hz sits at {p20*100:.0f} % of travel and 20 kHz at {p20k*100:.0f} %. The octaves beyond each end are the allowance for the expo pair\'s lot-to-lot spread: nothing trims the centre.')
cvr = [r for r in rows if r[0] == 0.1]
say(f'CUTOFF_CV: {np.log2(cvr[-1][2]/cvr[0][2])/3.3:.2f} octaves per volt ({3.3/np.log2(cvr[-1][2]/cvr[0][2]):.3f} V per octave), measured 0 to 3.3 V.')
fig, ax = plt.subplots(2, 3, figsize=(13, 6))
for k, key in enumerate(((0.1, 0), (0.5, 0), (0.93, 0))):
    t, lpw, bpw, h = waves[key]; n = int(3 / h['f'] / (t[1] - t[0])); tt = (t[:n] - t[0]) * h['f']
    ax[0, k].plot(tt, lpw[:n], label='LP', color='#d62728'); ax[0, k].plot(tt, bpw[:n], label='BP', color='#1f77b4', lw=1)
    ax[0, k].set_title(f'{h["f"]:.1f} Hz   LP THD {h["thd"]*100:.2f} %'); ax[0, k].set_xlabel('periods'); ax[0, k].grid(alpha=.3); ax[0, k].set_ylim(0.6, 2.8)
    tu = np.linspace(t[0], t[-1], 1 << 15); x = np.interp(tu, t, lpw); x = (x - x.mean()) * np.blackman(len(x)); sp = np.abs(np.fft.rfft(x)); sp /= sp.max()
    ax[1, k].semilogy(np.fft.rfftfreq(len(x), tu[1] - tu[0]) / h['f'], sp, color='#d62728'); ax[1, k].set_xlim(0, 8); ax[1, k].set_ylim(1e-5, 2); ax[1, k].set_xlabel('harmonic number'); ax[1, k].grid(alpha=.3)
ax[0, 0].set_ylabel('V'); ax[0, 0].legend(); ax[1, 0].set_ylabel('LP spectrum (relative)')
fig.suptitle('Rebuilt on the library blocks: self-oscillation at 20 Hz, mid and 20 kHz'); plt.tight_layout(); plt.savefig(os.path.join(DOC, '07_rebuild_self_oscillation.png'), dpi=110); plt.close()

say('\n## 3. Cell voltage (nothing adjusted)\n')
say('| cell | frequency, pot 50 % | LP amplitude | LP THD | frequency, pot 93 % | LP THD |')
say('|---|---|---|---|---|---|')
for vbat in (3.0, 3.6, 4.2):
    a, _, _ = bench.osc(0.5, 420, vbat=vbat); b, _, _ = bench.osc(0.93, 20000, vbat=vbat, ncyc=500)
    say(f'| {vbat:.1f} V | {a["f"]:.1f} Hz | {a["amp"]*1e3:.0f} mV pk | {a["thd"]*100:.2f} % | {b["f"]:.0f} Hz | {b["thd"]*100:.2f} % |')

say('\n## 4. Temperature\n')
say('The only compensation is the two-transistor expo: Q5\'s Vbe cancels Q6\'s. Expo current against its 27 C value:\n')
say('| CUTOFF pot | octaves from centre | 0 C | 50 C |')
say('|---|---|---|---|')
tc = {}
for pot in (0.1, 0.3, 0.5, 0.7, 0.93):
    I = {T: -bench.op(['@q6[ic]'], pots={'RV1': pot}, temp=T)[0] for T in (0, 10, 20, 27, 35, 50)}
    o = np.log2(I[27] / (-bench.op(['@q6[ic]'], pots={'RV1': 0.5})[0])); tc[o] = [100 * (I[T] / I[27] - 1) for T in I]
    say(f'| {pot*100:.0f} % | {o:+.1f} | {100*(I[0]/I[27]-1):+.0f} % | {100*(I[50]/I[27]-1):+.0f} % |')
say('\nThe OTA\'s own gm also falls 0.33 %/K, so the cutoff itself:\n')
say('| CUTOFF pot | 0 C | 27 C | 50 C | LP THD at 0 / 27 / 50 C | LP amplitude |')
say('|---|---|---|---|---|---|')
for pot, fe in ((0.1, 20), (0.5, 420), (0.93, 20000)):
    r = [bench.osc(pot, fe, temp=T, ncyc=450)[0] for T in (0, 27, 50)]
    say(f'| {pot*100:.0f} % | {r[0]["f"]:.1f} Hz | {r[1]["f"]:.1f} Hz | {r[2]["f"]:.1f} Hz | {r[0]["thd"]*100:.2f} / {r[1]["thd"]*100:.2f} / {r[2]["thd"]*100:.2f} % | {r[0]["amp"]*1e3:.0f} / {r[1]["amp"]*1e3:.0f} / {r[2]["amp"]*1e3:.0f} mV pk |')

say('\n## 5. Filter tolerances\n')
say('| case (pot 93 %, about 20 kHz) | frequency | LP THD | BP THD |')
say('|---|---|---|---|')
for name, kw in (('nominal', {}), ('op-amp GBW 0.7 MHz', dict(gbw=0.7e6)), ('op-amp GBW 1.3 MHz', dict(gbw=1.3e6)), ('U3 offsets +4 mV / +4 mV (data-sheet max)', dict(mismatch={'U3A': 1.17, 'U3B': 1.17})), ('U3 offsets +4 mV / -4 mV', dict(mismatch={'U3A': 1.17, 'U3B': 0.855}))):
    lp, bp, _ = bench.osc(0.93, 20000, ncyc=500, **kw)
    say(f'| {name} | {lp["f"]:.0f} Hz | {lp["thd"]*100:.2f} % | {bp["thd"]*100:.2f} % |')
a = bench.op(['v(lp)', 'v(bp)'], pots={'RV1': 0.1}); b = bench.op(['v(lp)', 'v(bp)'], pots={'RV1': 0.93})
say(f'\nControl feedthrough, RES down, no input: sweeping the cutoff 20 Hz to 20 kHz moves LP by {1e3*(b[0]-a[0]):+.1f} mV and BP by {1e3*(b[1]-a[1]):+.1f} mV DC.')

say('\n## 6. VCA (LP replaced by a 2.14 V p-p source: the filter\'s passband level for a 1 V p-p input, above its self-oscillating sine)\n')
def vca(amp=1.07, f=1000, vcv=3.3, dirt=0.0, null=0.5, ncyc=10, **kw):
    body = f"VA audio_in 0 0\nVC cutoff_cv 0 0\nVV vca_cv 0 {vcv}\nVT lp 0 dc 1.667 sin(1.667 {amp} {f})\n" + f""".nodeset v(bp)=1.667 v(o1)=1.667 v(o2)=1.667 v(vrs)=1.667
.control
set noaskquit
tran {1/f/500} {(ncyc+80)/f} {80/f} {1/f/500}
set filetype=binary
write _v.raw v(vca_dc) v(inp) v(inn) v(lp)
.endc"""
    # the source stands in for the filter's LP output, so the filter's own loop is opened at R18: left closed,
    # the forced LP node overdrove the first integrator through it at low frequency, the clamp diodes dumped
    # that into VRS, and the VCA was charged with 0.5 % at 20 Hz that it does not make (review 11/15)
    kw['edits'] = dict({'R18': '1000MΩ'}, **kw.get('edits', {}))
    bench.run(body, name='v', pots={'RV1': 0.5, 'RV2': 0.0, 'RV4': dirt, 'RV3': null}, **kw)
    d = vb.readraw('_v.raw'); return vb.harmonics(d['time'], d['v(vca_dc)']), d
def step(null, **kw):
    return vca(amp=0, vcv=3.3, null=null, ncyc=2, **kw)[1]['v(vca_dc)'].mean() - vca(amp=0, vcv=0, null=null, ncyc=2, **kw)[1]['v(vca_dc)'].mean()   # a flat line: its mean, not a harmonic fit
def find_null(**kw):
    lo, hi = 0.05, 0.95; flo = step(lo, **kw)
    for _ in range(14):
        mid = (lo + hi) / 2; fm = step(mid, **kw)
        if (fm > 0) == (flo > 0): lo, flo = mid, fm
        else: hi = mid
    return (lo + hi) / 2
n0 = find_null()
say(f'RV3 (NULL) set so a 0 to 3.3 V step on VCA_CV leaves the output DC unmoved: {n0*100:.0f} % of travel.\n')
say('| condition | output | THD | 2nd | 3rd |')
say('|---|---|---|---|---|')
for name, kw in (('2.14 V p-p in, 1 kHz, CV 3.3 V, DIRT down', {}), ('20 Hz', dict(f=20, ncyc=4)), ('10 kHz', dict(f=10000)), ('CV 1.0 V', dict(vcv=1.0)), ('CV 0.2 V', dict(vcv=0.2)), ('CV 0 V', dict(vcv=0)),
                 ('0 C', dict(temp=0)), ('50 C', dict(temp=50)), ('cell 3.0 V', dict(vbat=3.0)), ('cell 4.2 V', dict(vbat=4.2)), ('RV3 left at mid travel (no null)', dict(null=0.5))):
    h, d = vca(**dict(dict(null=n0), **kw))
    say(f'| {name} | {2*h["amp"]*1e3:.1f} mV p-p | {h["thd"]*100:.3f} % | {h["h"][0]*100:.3f} % | {h["h"][1]*100:.3f} % |')
say('\n| case | DC step for VCA_CV 0 to 3.3 V | THD |')
say('|---|---|---|')
for name, mm in (('nominal, nulled', {}), ('U5B offset 2 mV, re-nulled', {'U5B': 1.08}), ('U5B offset 4 mV (max), re-nulled', {'U5B': 1.17})):
    n = find_null(mismatch=mm); h, _ = vca(null=n, mismatch=mm)
    say(f'| {name} | {step(n, mismatch=mm)*1e3:+.2f} mV | {h["thd"]*100:.3f} % |')
h, _ = vca(null=n0 + 0.01); say(f'| nominal, RV3 1 % of travel off | {step(n0+0.01)*1e3:+.2f} mV | {h["thd"]*100:.3f} % |')
say('\nDIRT, 2.14 V p-p in, 1 kHz, CV 3.3 V:\n')
say('| DIRT pot | at the OTA | output | THD |')
say('|---|---|---|---|')
dirt = []; dw = {}
for dz in (0.0, 0.1, 0.25, 0.5, 0.75, 1.0):
    h, d = vca(dirt=dz, null=n0); dirt.append((dz, h['thd'])); dw[dz] = (d['time'], d['v(vca_dc)'], d['v(lp)'])
    say(f'| {dz*100:.0f} % | {np.ptp(d["v(inp)"]-d["v(inn)"])*500:.0f} mV pk | {2*h["amp"]:.2f} V p-p | {h["thd"]*100:.2f} % |')
fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
for dz, c in ((0.0, '#1f77b4'), (0.25, '#2ca02c'), (0.5, '#ff7f0e'), (1.0, '#d62728')):
    t, vo, vi = dw[dz]; n = int(2e-3 / (t[1] - t[0])); ax[0].plot((t[:n] - t[0]) * 1e3, vo[:n] - vo.mean(), color=c, label=f'DIRT {dz*100:.0f} %'); ax[1].plot(vi[:n] - 1.667, vo[:n] - vo.mean(), color=c, lw=1)
ax[0].set_xlabel('ms'); ax[0].set_ylabel('VCA output (V, DC removed)'); ax[0].legend(fontsize=8); ax[0].grid(alpha=.3); ax[0].set_title('1 kHz, 2.14 V p-p in')
ax[1].set_xlabel('input (V)'); ax[1].set_ylabel('output (V)'); ax[1].grid(alpha=.3); ax[1].set_title('transfer curve: linear to tanh')
ax[2].semilogy([x[0] * 100 for x in dirt], [x[1] * 100 for x in dirt], 'o-', color='#d62728'); ax[2].axhline(0.1, color='k', ls='--', lw=1)
ax[2].set_xlabel('DIRT pot (%)'); ax[2].set_ylabel('THD %'); ax[2].grid(alpha=.3, which='both'); ax[2].set_title('distortion vs DIRT (spec clean: 0.1 %)')
plt.tight_layout(); plt.savefig(os.path.join(DOC, '08_rebuild_vca_dirt.png'), dpi=110); plt.close()
open('results.md', 'w').write('# Verification results (rebuilt on the library blocks)\n\nGenerated by `sim/verify.py` from `docs/voice-backend.txt`. The only source is the cell.\n\n' + '\n'.join(OUT) + '\n')
