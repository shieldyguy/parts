#!/usr/bin/env python3
"""One placed block's arrangement onto its siblings, as `pcb put` lines.

    python3 docs/repeat.py V1 V2 V3 ...      print the put lines (mm, Y up, degrees CCW)

The eight voices are one circuit pasted eight times, and so are the four
resonance pairs: a voice is placed once and the others take the same
arrangement, turned as their root is turned. The parts pair by their order
on the circuit file's block lines (sch paste writes every copy in the block's
own part order). Each sibling's root must stand where it belongs first; it is
not moved. `pcb propose` drafts in words about the root, which do not turn
with it, so the copy is made from the poses on the board.
"""
import math, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOARD = os.path.join(HERE, 'kicad', 'rdco.kicad_pcb')
CIRCUIT = os.path.join(HERE, 'docs', 'rdco.txt')


def blocks():
    out = {}
    for line in open(CIRCUIT):
        if line.startswith('block '):
            w = line.split()
            refs = []
            for r in w[2:]:
                r = re.sub(r'(?<=\d)[A-E]$', '', r)      # U5A -> U5
                if r not in refs:
                    refs.append(r)
            out[w[1]] = refs
    return out


def poses(board=BOARD):
    """ref -> (x, y, deg) in the tools' frame: mm, Y up, degrees CCW."""
    text = open(board).read()
    out = {}
    for m in re.finditer(r'\(footprint\s+"[^"]*"(.*?)\(property\s+"Reference"\s+"([^"]+)"', text, re.S):
        tr = re.search(r'\(translate\s+(-?[\d.]+)\s+(-?[\d.]+)\)', m.group(1))
        ro = re.search(r'\(rotate\s+(-?[\d.]+)\)', m.group(1))
        out[m.group(2)] = (float(tr.group(1)), -float(tr.group(2)), float(ro.group(1)) % 360 if ro else 0.0)
    return out


def root_of(refs, pos):
    """The block's root: the part named on the command line, else the first U with the most pads is not known
    here, so: the second distinct U (the TLV9064) for a voice, the first for anything else."""
    us = [r for r in refs if r.startswith('U')]
    return us[1] if len(us) > 6 else us[0]


def main(argv):
    src, dst = argv[0], argv[1:]
    b, pos = blocks(), poses()
    a = b[src]
    ra = root_of(a, pos)
    x1, y1, t1 = pos[ra]
    lines = []
    for name in dst:
        c = b[name]
        assert len(c) == len(a), (name, len(c), len(a))
        rc = c[a.index(ra)]
        xk, yk, tk = pos[rc]
        dt = math.radians(tk - t1)
        cs, sn = math.cos(dt), math.sin(dt)
        for p, q in zip(a, c):
            if p == ra:
                continue
            x, y, t = pos[p]
            dx, dy = x - x1, y - y1
            lines.append('put %s %.4f %.4f %g' % (q, xk + dx * cs - dy * sn, yk + dx * sn + dy * cs, (t + tk - t1) % 360))
    print('; '.join(lines))


if __name__ == '__main__':
    main(sys.argv[1:])
