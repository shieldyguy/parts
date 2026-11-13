"""Simulation harness: deck from the drawn netlist + ngspice + harmonic analysis."""
import os, re, subprocess, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import net2spice

NET = os.path.join(HERE, 'voice-backend.net')
if not os.path.exists(NET) or os.environ.get('VB_REEXPORT'):
    net2spice.export_netlist(NET)


def run(body, name='run', **kw):
    """body: sources + .control block. Returns stdout. kw goes to net2spice.deck (pots, trims, mismatch, ...)."""
    d, comps, nets = net2spice.deck(NET, **kw)
    fn = os.path.join(HERE, f'_{name}.cir')
    open(fn, 'w').write(d + body + '\n.end\n')
    r = subprocess.run(['ngspice', '-b', fn], capture_output=True, text=True, cwd=HERE)
    return r.stdout + r.stderr


def readraw(fn):
    b = open(os.path.join(HERE, fn), 'rb').read(); h, d = b.split(b'Binary:\n', 1); h = h.decode()
    nv = int(re.search(r'No. Variables:\s*(\d+)', h).group(1)); npnt = int(re.search(r'No. Points:\s*(\d+)', h).group(1))
    names = [l.split()[1] for l in h.split('Variables:\n')[1].strip().split('\n')]
    a = np.frombuffer(d, dtype=np.float64, count=nv * npnt).reshape(npnt, nv)
    return {n: a[:, i] for i, n in enumerate(names)}


def harmonics(t, v, nh=9):
    """frequency from zero crossings, then a least-squares fit of the first nh harmonics"""
    tu = np.linspace(t[0], t[-1], len(t)); vu = np.interp(tu, t, v); x = vu - vu.mean()
    zc = np.where((x[:-1] < 0) & (x[1:] >= 0))[0]
    if len(zc) < 3:
        return dict(f=0.0, amp=float(np.ptp(vu) / 2), thd=float('nan'), dc=float(vu.mean()), h=[0, 0, 0])
    tz = tu[zc] - x[zc] * (tu[zc + 1] - tu[zc]) / (x[zc + 1] - x[zc])
    f = (len(tz) - 1) / (tz[-1] - tz[0])
    sel = (tu >= tz[0]) & (tu <= tz[-1]); tt = tu[sel]; xx = vu[sel]
    cols = [np.ones_like(tt)]
    for k in range(1, nh + 1):
        cols += [np.cos(2 * np.pi * k * f * tt), np.sin(2 * np.pi * k * f * tt)]
    co = np.linalg.lstsq(np.array(cols).T, xx, rcond=None)[0]
    h = [float(np.hypot(co[2 * k - 1], co[2 * k])) for k in range(1, nh + 1)]
    return dict(f=float(f), amp=h[0], thd=float(np.sqrt(sum(a * a for a in h[1:])) / h[0]), dc=float(co[0]), h=[a / h[0] for a in h[1:4]])


SRC = """
VAIN audio_in 0 {ain}
VCCV cutoff_cv 0 {ccv}
VVCV vca_cv 0 {vcv}
"""


def sources(ain='0', ccv='0', vcv='0'):
    return SRC.format(ain=ain, ccv=ccv, vcv=vcv)
