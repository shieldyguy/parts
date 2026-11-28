"""Run the voice core (sim/core.cir) and measure it the way a bench would:
with full sight of both integrators. Used to characterise the core and as the
referee for the firmware's servo, which sees far less."""
import os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdco

DECK = os.path.join(rdco.ROOT, 'sim', 'core.cir')
VREF = 1.024


def run(fevent, iabc, iq, level=0.8, level2=0.0, ncyc=10, twin=None, ppc=3000, deck=DECK,
        tag='core', **extra):
    """Simulate ncyc periods. Returns the raw vectors plus the run's settings."""
    T = 1.0 / fevent
    if twin is None:
        twin = reset_width(fevent)
    step = min(T / ppc, 6 * twin)       # see rdco.reset_pwl: keep the longest step near the pulse width
    p = dict(fevent=fevent, iabc=iabc, iq=iq, level=level, level2=level2, twin=twin,
             tstop=(ncyc + 0.02) * T, tstep=step)
    p.update(extra)
    raw = '%s_%d.raw' % (tag, os.getpid())
    with open(deck) as f:
        text = f.read()
    text = text.replace('write core.raw', 'write ' + raw)
    tmp = os.path.join(os.path.dirname(deck), '%s_%d.cir' % (tag, os.getpid()))
    with open(tmp, 'w') as f:
        f.write(text)
    edge = 5e-9
    try:
        for attempt in range(12):
            try:
                rdco.run(tmp, p, edit=lambda x: rdco.use_pwl_reset(x, T, twin, ncyc, 3.3, edge))
                d = rdco.read_raw(os.path.join(os.path.dirname(deck), raw))
                rdco.check_resets(d['time'], d['v(reset)'], T, twin, ncyc)
                break
            except rdco.SkippedReset:
                # ngspice stepped over a reset pulse: not the circuit. Count it and
                # run again with a shorter longest step (it happens when the
                # longest step is many times the pulse width).
                rdco.SKIPS += 1
                if attempt == 11:
                    raise
                p['tstep'] = p['tstep'] * 0.45
            except rdco.Stalled:
                # see rdco.Stalled: run again with the reset edge a hair longer
                # and the longest step a little shorter
                if attempt == 11:
                    raise
                edge *= 1.07
                p['tstep'] = p['tstep'] * 0.93
    finally:
        for fn in (tmp, os.path.join(os.path.dirname(deck), raw)):
            if os.path.exists(fn):
                os.unlink(fn)
    d['_T'] = T
    d['_ncyc'] = ncyc
    d['_twin'] = twin
    d['_level'] = level
    d['_level2'] = level2
    return d


def reset_width(f, f_tim=170e6, want=1e-6):
    """The reset pulse the voice timer makes at pitch f: a whole number of
    prescaled ticks, as in mcu/notes.py."""
    psc = max(1, math.ceil(f_tim / f / 65536.0))
    return max(1, round(want * f_tim / psc)) * psc / f_tim


def measure(d, skip=None, m=2048, out='v(lp)'):
    """THD of the output over the settled periods, and the state of the pair
    just before and just after a reset (relative to vref)."""
    T, n = d['_T'], d['_ncyc']
    skip = n // 2 if skip is None else skip
    nper = n - skip
    t = d['time']
    x = rdco.periods(t, d[out], skip * T, T, nper, m)
    h = rdco.harmonics(x, nper)
    r = dict(thd=rdco.thd(x, nper) * 100, thd20k=rdco.thd(x, nper, 1 / T, 20e3) * 100,
             fund=h[0], dc=float(np.mean(x)) - VREF,
             inh=rdco.inharmonic(x, nper)[0] if nper > 1 else 0.0)
    k = n - 1                                   # the last whole reset in the run
    tr = k * T
    pre = tr - 0.004 * T - 20e-9                # a little before the reset edge
    post = tr + d['_twin'] + 0.004 * T          # the same distance after release
    lp = lambda tt: float(np.interp(tt, t, d['v(lp)'])) - VREF
    bp = lambda tt: float(np.interp(tt, t, d['v(bp)'])) - VREF
    seg = (t >= (k - 1) * T + d['_twin']) & (t < tr)
    c1 = 0.5 * (d['v(lp)'][seg].max() + d['v(lp)'][seg].min()) - VREF     # centre of the turn
    c2 = 0.5 * (d['v(bp)'][seg].max() + d['v(bp)'][seg].min()) - VREF
    a_pre = math.atan2(-(bp(pre) - c2), lp(pre) - c1)
    a_post = math.atan2(-(bp(post) - c2), lp(post) - c1)
    r_pre = math.hypot(lp(pre) - c1, bp(pre) - c2)
    r_post = math.hypot(lp(post) - c1, bp(post) - c2)
    w = 2 * math.pi / T
    # Had the pair turned at exactly the pitch with no loss, the angle would
    # advance by w*(post - pre) between the two samples: it stands still for
    # twin, and the reset's jump is the part of the turn it had not finished,
    # which is exactly that long (ideal/budget.py shows this is the target).
    gap = post - pre
    r.update(c1=c1, c2=c2, r_pre=r_pre, r_post=r_post,
             dphi=(a_post - a_pre - w * gap + math.pi) % (2 * math.pi) - math.pi,
             dr=r_post / r_pre - 1.0,
             lp_min=float(d['v(lp)'][seg].min()), lp_max=float(d['v(lp)'][seg].max()),
             bp_min=float(d['v(bp)'][seg].min()), bp_max=float(d['v(bp)'][seg].max()))
    # dphi > 0: the reset had to push the pair forward, so it turns too slowly.
    # dr > 0: the reset had to enlarge the turn, so the ring is losing.
    r['detune'] = -r['dphi'] / (2 * math.pi)       # (fres - fevent)/fevent, about
    r['damp'] = r['dr'] / math.pi                   # 1/Q, about
    return r


def tune(fevent, iabc, iq, level=0.8, iters=6, gq=None, verbose=False, **kw):
    """Bench tuning: adjust the two bias currents until the reset is a no-op.
    gq is d(damp)/d(iq); found by a probe step if not given."""
    hist = []
    r = None
    for i in range(iters):
        d = run(fevent, iabc, iq, level, **kw)
        r = measure(d)
        hist.append((iabc, iq, r['detune'], r['damp'], r['thd']))
        if verbose:
            print('   iabc %.5g  iq %.4g  detune %+.4f %%  damp %+.4f %%  THD %.4f %%' % (
                iabc, iq, 100 * r['detune'], 100 * r['damp'], r['thd']))
        if abs(r['detune']) < 2e-4 and abs(r['damp']) < 2e-4:
            break
        iabc_new = iabc * (1 - r['detune'])
        if gq is None:
            gq = 383.0 / (2 * 0.02585)           # damp per amp of iq: gm3 * (R2 || R1)
        iq_new = max(iq - r['damp'] / gq, 1e-12)
        iabc, iq = iabc_new, iq_new
    return iabc, iq, r, hist


if __name__ == '__main__':
    f = float(sys.argv[1]) if len(sys.argv) > 1 else 440.0
    ia = f / 24.2e6
    print('tuning the core at %g Hz' % f)
    ia, iq, r, h = tune(f, ia, 1e-9, verbose=True)
    print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()})
