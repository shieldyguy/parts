"""Shared helpers: run ngspice on a deck with parameters overridden, read what
it wrote, and measure a periodic wave (harmonics, THD, anything inharmonic).

Needs python3 with numpy, and ngspice on the PATH. Nothing else.
"""
import os, re, subprocess, tempfile
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def flatten(path, seen=()):
    """A deck with every .include pasted in (paths relative to the file that
    names them), so that one text holds every .param."""
    path = os.path.abspath(path)
    if path in seen:
        raise RuntimeError('include loop at ' + path)
    out = []
    with open(path) as f:
        for line in f:
            m = re.match(r'^\.include\s+(\S+)', line, re.I)
            if m:
                inc = os.path.join(os.path.dirname(path), m.group(1))
                out.append('* ---- from %s\n' % os.path.relpath(inc, ROOT))
                out.append(flatten(inc, seen + (path,)))
                out.append('* ---- end %s\n' % os.path.relpath(inc, ROOT))
            else:
                out.append(line)
    return ''.join(out)


def reset_pwl(period, width, ncyc, vhi, edge=5e-9):
    """The reset pulse train written out point by point. ngspice now and then
    loses a breakpoint of a PULSE source and steps clean over a 1 us pulse.
    A PWL source does it less often but still does (its breakpoints are
    chained, each set when the one before is landed on), so every run is
    checked afterwards with check_resets and repeated if a pulse is missing.

    There is no pulse at time zero: every deck starts with its capacitors
    already on their reset levels (.ic), and a pulse in the first microsecond
    of a run is where ngspice is most likely to stall."""
    pts = ['0 0']
    for k in range(1, int(ncyc) + 2):
        t = k * period
        pts.append('%r 0' % t)
        pts.append('%r %g' % (t + edge, vhi))
        pts.append('%r %g' % (t + edge + width, vhi))
        pts.append('%r 0' % (t + 2 * edge + width))
    return 'PWL(' + ' '.join(pts) + ')'


def use_pwl_reset(text, period, width, ncyc, vhi, edge=5e-9):
    """Swap a deck's `VRST reset 0 PULSE(...)` line for the explicit train."""
    pat = re.compile(r'^VRST\s+reset\s+0\s+PULSE\(.*$', re.M | re.I)
    if not pat.search(text):
        raise KeyError('deck has no VRST reset 0 PULSE(...) line')
    return pat.sub(lambda m: 'VRST reset 0 ' + reset_pwl(period, width, ncyc, vhi, edge), text, count=1)


def use_reset_times(text, times, width, vhi, edge=5e-9):
    """The same, for resets at the listed times (they need not be evenly
    spaced). A reset at time zero is left out, as above."""
    times = [t for t in times if t > 0]
    pts = ['0 0']
    for t in times:
        pts += ['%r 0' % t, '%r %g' % (t + edge, vhi), '%r %g' % (t + edge + width, vhi),
                '%r 0' % (t + 2 * edge + width)]
    pat = re.compile(r'^VRST\s+reset\s+0\s+PULSE\(.*$', re.M | re.I)
    if not pat.search(text):
        raise KeyError('deck has no VRST reset 0 PULSE(...) line')
    src = 'PWL(' + ' '.join(pts) + ')' if times else '0'
    return pat.sub(lambda m: 'VRST reset 0 ' + src, text, count=1)


class Stalled(RuntimeError):
    """ngspice gave up with "timestep too small". In these decks that is not the
    circuit. Around a reset edge the steps are well under a nanosecond, and a
    microfarad capacitor is then tens of thousands of siemens beside junctions
    of picosiemens: about as much spread as double precision holds. When a
    step then happens to land a few picoseconds short of an edge, ngspice
    makes the next a tenth of that, the arithmetic gives out, and it never
    recovers. The decks raise gmin to 1e-11 S (10 pA per volt, 0.01 % of the
    smallest signal current) to keep clear of it. Where the steps fall is
    otherwise chance, so a run that still stalls is repeated with the reset
    edge a hair longer and the longest step a little shorter."""


class SkippedReset(RuntimeError):
    pass


def check_resets(t, vreset, period, width, ncyc, vhi=3.3):
    """Every period must show its reset pulse in the simulated data."""
    for k in range(1, int(ncyc)):
        m = (t > k * period) & (t < k * period + width + 40e-9)
        if not m.any() or vreset[m].max() < 0.8 * vhi:
            raise SkippedReset('the simulator stepped over the reset of period %d' % k)


def check_reset_times(t, vreset, times, width, vhi=3.3):
    for k, t0 in enumerate(times):
        if t0 <= 0:
            continue
        m = (t > t0) & (t < t0 + width + 40e-9)
        if not m.any() or vreset[m].max() < 0.8 * vhi:
            raise SkippedReset('the simulator stepped over reset %d' % k)


def set_params(text, params):
    """Replace the value on each `.param name=value` line named in params."""
    for k, v in params.items():
        pat = re.compile(r'^(\.param\s+%s\s*=\s*)(\{[^}]*\}|\S+)' % re.escape(k), re.M | re.I)
        if not pat.search(text):
            raise KeyError('deck has no .param %s' % k)
        text = pat.sub(lambda m: m.group(1) + ('{%s}' % v if isinstance(v, str) else repr(float(v))), text, count=1)
    return text


STALLS = 0      # how many runs had to be retried; scripts report it
SKIPS = 0       # how many runs were repeated because ngspice stepped over a reset pulse
# What each retry adds to the deck's .options line (later entries win). None
# of these moves a result by more than the last digit shown; they change the
# path the solver takes, which is all a stalled run needs.
RETRIES = ['abstol=1e-11', 'trtol=20', 'reltol=3e-5 abstol=1e-11', 'gmin=1e-12 trtol=10',
           'reltol=1e-4 abstol=1e-11', 'abstol=1e-11 trtol=20 itl4=300',
           'reltol=1e-4 abstol=1e-10 vntol=1e-6 trtol=20']


def run(deck, params=None, control=None, cwd=None, keep=False, timeout=3600, _retry=0, edit=None):
    """Run a deck. `control` replaces the deck's own .control block.
    Returns ngspice's printed output."""
    text = flatten(deck)
    if params:
        text = set_params(text, params)
    if edit:
        text = edit(text)
    if _retry:
        text = re.sub(r'^(\.options .*)$', lambda m: m.group(1) + ' ' + RETRIES[_retry - 1], text,
                      count=1, flags=re.M | re.I)
    if control is not None:
        text = re.sub(r'^\.control.*?^\.endc\s*$', '.control\n' + control.strip() + '\n.endc', text,
                      count=1, flags=re.M | re.S | re.I)
    cwd = cwd or os.path.dirname(os.path.abspath(deck))
    fd, tmp = tempfile.mkstemp(suffix='.cir', dir=cwd)
    with os.fdopen(fd, 'w') as f:
        f.write(text)
    try:
        p = subprocess.run(['ngspice', '-b', os.path.basename(tmp)], cwd=cwd, capture_output=True,
                           text=True, timeout=timeout)
    finally:
        if not keep:
            os.unlink(tmp)
    out = p.stdout + p.stderr
    if 'Timestep too small' in out and _retry < len(RETRIES):
        # ngspice's step control can stall at a reset edge: one rejected step
        # shrinks the next until capacitor currents are all rounding noise.
        # The circuit is not at fault; a slightly different path gets past.
        # Count it, and try again with the next variation.
        global STALLS
        STALLS += 1
        if params and 'tstep' in params:
            params = dict(params)
            params['tstep'] = float(params['tstep']) * 0.91      # a different time grid as well
        return run(deck, params, control, cwd, keep, timeout, _retry + 1, edit)
    low = out.lower()
    if 'timestep too small' in low:
        raise Stalled('ngspice stalled on %s:\n%s' % (deck, out[-600:]))
    if 'simulation(s) aborted' in low or 'fatal' in low:
        raise RuntimeError('ngspice failed on %s:\n%s' % (deck, out[-3000:]))
    return out


def read_raw(path):
    """Read an ngspice binary rawfile (real data). Returns {name: array}."""
    with open(path, 'rb') as f:
        buf = f.read()
    head, _, data = buf.partition(b'Binary:\n')
    names, nvar, npts, invars = [], 0, 0, False
    for line in head.decode('latin1').splitlines():
        if line.startswith('No. Variables:'):
            nvar = int(line.split(':')[1])
        elif line.startswith('No. Points:'):
            npts = int(line.split(':')[1])
        elif line.startswith('Variables:'):
            invars = True
        elif invars and line.strip():
            names.append(line.split()[1].lower())
    a = np.frombuffer(data, dtype='<f8', count=nvar * npts).reshape(npts, nvar)
    return {n: a[:, i].copy() for i, n in enumerate(names)}


def meas(out, name):
    """Pull a `meas` result out of ngspice's printed output."""
    m = re.search(r'^%s\s*=\s*([-+0-9.eE]+)' % re.escape(name), out, re.M)
    if not m:
        raise KeyError('no measurement %s in output' % name)
    return float(m.group(1))


def periods(t, v, t0, period, nper, m=1024):
    """Resample nper whole periods starting at t0 onto m points per period."""
    tt = t0 + np.arange(nper * m) * (period / m)
    if tt[-1] > t[-1] or tt[0] < t[0]:
        raise ValueError('asked for %g..%g s, have %g..%g s' % (tt[0], tt[-1], t[0], t[-1]))
    return np.interp(tt, t, v)


def spectrum(x):
    """Single-sided amplitude spectrum of a block of whole periods."""
    n = len(x)
    s = np.abs(np.fft.rfft(x)) * 2.0 / n
    s[0] /= 2
    return s


def harmonics(x, nper):
    """Amplitudes of harmonics 1.. of a block holding nper whole periods."""
    s = spectrum(x)
    return s[nper::nper]


def thd(x, nper, fund=None, fmax=None, nmax=None):
    """Total harmonic distortion: every harmonic from the 2nd up, over the 1st.
    fmax (with fund) or nmax limits how far up it counts; default is all of
    them up to half the points per period."""
    h = harmonics(x, nper)
    top = len(h) - 1                      # leave the Nyquist bin out
    if nmax:
        top = min(top, nmax)
    if fmax and fund:
        top = min(top, int(fmax // fund))
    return float(np.sqrt(np.sum(h[1:top] ** 2)) / h[0]) if top > 1 else 0.0


def inharmonic(x, nper):
    """What is in the block that is not a harmonic of its period: the largest
    such line and the total, both relative to the fundamental. A wave that
    repeats exactly has nothing here; aliasing puts lines here."""
    s = spectrum(x)
    k = np.arange(len(s))
    off = (k % nper != 0) & (k > 0) & (k < len(s) - 1)
    f1 = s[nper]
    return float(s[off].max() / f1), float(np.sqrt(np.sum(s[off] ** 2)) / f1), int(k[off][s[off].argmax()])


def db(x):
    return 20 * np.log10(max(x, 1e-300))


def midi_hz(n, a4=440.0):
    return a4 * 2.0 ** ((n - 69) / 12.0)


def cents(f, fref):
    return 1200.0 * np.log2(f / fref)
