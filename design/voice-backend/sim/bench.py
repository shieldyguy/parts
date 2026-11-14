"""Benches on the circuit file (stand-in for tools' sim): self-oscillation, VCA, cell voltage, temperature."""
import ckt, vb, subprocess, re, os, numpy as np
def run(body, name='c', **kw):
    open(os.path.join(vb.HERE, f'_{name}.cir'), 'w').write(ckt.deck(**kw) + body + '\n.end\n')
    r = subprocess.run(['ngspice', '-b', f'_{name}.cir'], capture_output=True, text=True, cwd=vb.HERE); return r.stdout + r.stderr
SRC = "VA audio_in 0 {a}\nVC cutoff_cv 0 {c}\nVV vca_cv 0 {v}\n"
CV0 = '1.6667'      # CUTOFF_CV idles at VREF (the library expo's summer); an open input reads the same
def op(exprs, a='0', c=CV0, v='0', **kw):
    out = run(SRC.format(a=a, c=c, v=v) + ".nodeset v(bp)=1.667 v(lp)=1.667 v(o1)=1.667 v(o2)=1.667 v(vrs)=1.667\n.control\nop\n" + '\n'.join(f'print {e}' for e in exprs) + "\n.endc", name='op', **kw)
    return [float(re.search(re.escape(e) + r'\s*=\s*(\S+)', out).group(1)) for e in exprs]
def osc(pot, fest, ccv=CV0, res=1.0, ncyc=300, keep=False, **kw):
    T = 1 / fest
    body = SRC.format(a='0', c=ccv, v='0') + f"""ISTART 0 o1 pulse(0 {47e-12*0.02/(T/20)} {T} {T/200} {T/200} {T/20} 1)
.nodeset v(bp)=1.667 v(lp)=1.667 v(o1)=1.667 v(o2)=1.667 v(vrs)=1.667
.control
set noaskquit
tran {T/300} {ncyc*T} {ncyc*T*0.7} {T/300}
set filetype=binary
write _osc.raw v(lp) v(bp) i(vcell) v(vref) v(abc) v(n1)
.endc"""
    out = run(body, name='osc', pots=dict({'RV1': pot, 'RV2': res}, **kw.pop('pots', {})), **kw)
    d = vb.readraw('_osc.raw'); lp = vb.harmonics(d['time'], d['v(lp)']); bp = vb.harmonics(d['time'], d['v(bp)'])
    return (lp, bp, -d['i(vcell)'].mean(), d) if keep else (lp, bp, -d['i(vcell)'].mean())
if __name__ == '__main__':
    print('op:', dict(zip(['vref','sum','vb2','abc','bp','lp','i'], op(['v(vref)','v(sum)','v(vb2)','v(abc)','v(bp)','v(lp)','i(vcell)']))))
    print('expo current uA at pot 0/0.5/1:', [round(-1e6*op(['@q6[ic]'], pots={'RV1': p})[0], 3) for p in (0, 0.5, 1)])
    for pot, fe in ((0.5, 700), (0.0, 20), (1.0, 20000)):
        lp, bp, i = osc(pot, fe)
        print(f"pot {pot}: f={lp['f']:9.1f} Hz LP {lp['amp']*1e3:4.0f} mVpk THD {lp['thd']*100:5.2f}% {[round(x*100,2) for x in lp['h'][:2]]} | BP {bp['amp']*1e3:4.0f} mV THD {bp['thd']*100:5.2f}% | cell {i*1e3:.2f} mA")
