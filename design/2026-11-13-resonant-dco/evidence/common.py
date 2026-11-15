"""Shared by the evidence scripts: where things are, how results are written,
and how to run jobs side by side."""
import json, os, sys, time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
# RDCO_CORE=33 (see tools/bench.py) runs everything on the house 3.3 V core; its
# reports are kept apart from the 11/13 core's
OUT = os.path.join(HERE, 'results33' if os.environ.get('RDCO_CORE') == '33' else 'results')
os.makedirs(OUT, exist_ok=True)


# What ngspice had to be helped through, counted across the worker processes:
# runs that stalled and were retried, runs repeated because a reset pulse was
# stepped over, and code pairs the servo test stepped past (see tools/rdco.py
# and bench.lock). Report.close() prints the totals in every report.
COUNTS = [0, 0, 0]


def _solver_counts():
    import rdco
    b = sys.modules.get('bench')
    return [rdco.STALLS, rdco.SKIPS, b.NUDGES if b is not None else 0]


def _counted(a):
    fn, job = a
    before = _solver_counts()
    out = fn(job)
    return out, [x - y for x, y in zip(_solver_counts(), before)]


def pmap(fn, jobs, procs=None):
    procs = procs or min(4, os.cpu_count() or 1)
    if procs <= 1 or len(jobs) <= 1:
        return [fn(j) for j in jobs]            # counted in this process
    with Pool(procs) as p:
        res = p.map(_counted, [(fn, j) for j in jobs], chunksize=1)
    for _, c in res:
        for i in range(3):
            COUNTS[i] += c[i]
    return [r for r, _ in res]


def save(name, obj):
    path = os.path.join(OUT, name)
    with open(path, 'w') as f:
        json.dump(obj, f, indent=1, sort_keys=True, default=float)
    return path


class Report:
    """Prints as it goes and keeps a copy in results/<name>.txt."""
    def __init__(self, name):
        self.path = os.path.join(OUT, name + '.txt')
        self.lines = []
        self.t0 = time.time()
        self.ok = True

    def __call__(self, text=''):
        print(text, flush=True)
        self.lines.append(text)

    def check(self, cond, text):
        self.ok = self.ok and bool(cond)
        self('%s  %s' % ('PASS' if cond else 'FAIL', text))
        return bool(cond)

    def close(self):
        n = [x + y for x, y in zip(COUNTS, _solver_counts())]
        self('ngspice: %d runs stalled and were retried; %d were repeated because it stepped over a reset pulse; '
             '%d code pairs would not simulate at all and were stepped past' % tuple(n))
        self('(%.0f s)' % (time.time() - self.t0))
        with open(self.path, 'w') as f:
            f.write('\n'.join(self.lines) + '\n')
        return 0 if self.ok else 1
