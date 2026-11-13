"""Shared by the evidence scripts: where things are, how results are written,
and how to run jobs side by side."""
import json, os, sys, time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
OUT = os.path.join(HERE, 'results')
os.makedirs(OUT, exist_ok=True)


def pmap(fn, jobs, procs=None):
    procs = procs or min(4, os.cpu_count() or 1)
    if procs <= 1 or len(jobs) <= 1:
        return [fn(j) for j in jobs]
    with Pool(procs) as p:
        return p.map(fn, jobs, chunksize=1)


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
        self('(%.0f s)' % (time.time() - self.t0))
        with open(self.path, 'w') as f:
            f.write('\n'.join(self.lines) + '\n')
        return 0 if self.ok else 1
