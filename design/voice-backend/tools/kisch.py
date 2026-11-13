"""A small KiCad 9 schematic writer: place library symbols, wire pin to pin, label, annotate.

Every wire is drawn between named pins, so the script also knows the netlist it intends;
`check_netlist()` compares that against what KiCad itself extracts from the written files.
"""
import uuid, math, collections
from gslib import f

FLIPTEST = None
NS = uuid.UUID('6f1c2a3e-5b7d-4c8e-9a10-b2c3d4e5f601')
G = 1.27


def uid(*k):
    return str(uuid.uuid5(NS, '/'.join(str(x) for x in k)))


def snap(v):
    return round(round(v / G) * G, 4)


def rnd(p):
    return (round(p[0], 4), round(p[1], 4))


# KiCad symbol transforms: sheet = at + M * (x, y_sym)
ROT = {0: (1, 0, 0, -1), 90: (0, -1, -1, 0), 180: (-1, 0, 0, 1), 270: (0, 1, 1, 0)}


def xf(rot, mirror, x, y):
    a, b, c, d = ROT[rot]
    # KiCad mirrors in sheet space after rotating: "mirror x" flips top/bottom as drawn, "mirror y" left/right.
    # In symbol space that is the other axis once the symbol is turned 90 or 270 (checked against kicad-cli).
    if mirror and rot in (90, 270):
        mirror = 'y' if mirror == 'x' else 'x'
    if mirror == 'x':
        y = -y
    elif mirror == 'y':
        x = -x
    return (a * x + b * y, c * x + d * y)


class Part:
    def __init__(self, sheet, sym, ref, value, at, rot, mirror, unit, fields):
        self.sheet, self.sym, self.ref, self.value = sheet, sym, ref, value
        self.at, self.rot, self.mirror, self.unit, self.fields = at, rot, mirror, unit, fields

    def p(self, number):
        """sheet coordinates of a pin's connection point"""
        ui, pin = self.sym.pin(number)
        if len(self.sym.units) > 1 and ui != self.unit:
            raise KeyError(f'{self.ref}: pin {number} is in unit {ui}, this is unit {self.unit}')
        dx, dy = xf(self.rot, self.mirror, pin.x, pin.y)
        return rnd((self.at[0] + dx, self.at[1] + dy))

    def pins(self):
        return [p.number for p in self.sym.units[self.unit - 1].pins]


class Sheet:
    def __init__(self, project, name, filename, title, paper='A3', page=1):
        self.project, self.name, self.filename, self.title, self.paper, self.page = project, name, filename, title, paper, page
        self.uuid = uid('sheet', filename)
        self.parts, self.wires, self.labels, self.hlabels, self.texts, self.rects = [], [], [], [], [], []
        self.ncs, self.subsheets, self.lines = [], [], []
        self.conn = []      # intended connections: list of sets of (ref, pin) / ('net', name)
        self.path = None    # instance path, set by Project
        self.syms = {}

    # ---- placement -------------------------------------------------------
    def place(self, sym, ref, value=None, at=(0, 0), rot=0, mirror=None, unit=1, ref_at=None, val_at=None,
              pin_at=None, fields=None, hide_value=False):
        """`at` is the symbol origin, or with pin_at=(number) the position of that pin."""
        self.syms[sym.name] = sym
        prt = Part(self, sym, ref, value if value is not None else sym.props.get('Value', ''), rnd(at), rot, mirror, unit, fields or {})
        if pin_at is not None:
            px, py = prt.p(pin_at)
            prt.at = rnd((2 * at[0] - px, 2 * at[1] - py))
        prt.ref_at, prt.val_at, prt.hide_value = ref_at, val_at, hide_value
        self.parts.append(prt)
        return prt

    # ---- wiring ----------------------------------------------------------
    def _pt(self, a):
        if isinstance(a, tuple) and len(a) == 2 and isinstance(a[0], Part):
            return a[0].p(a[1])
        return rnd(a)

    def wire(self, *pts):
        """polyline through points; a point is (x, y) or (part, pin). Segments must be orthogonal."""
        P = [self._pt(a) for a in pts]
        for a, b in zip(P, P[1:]):
            if a == b:
                continue
            if abs(a[0] - b[0]) > 1e-6 and abs(a[1] - b[1]) > 1e-6:
                raise ValueError(f'{self.name}: diagonal wire {a} -> {b}')
            self.wires.append((a, b))
        return P[-1]

    def hv(self, a, b):
        """horizontal first, then vertical"""
        A, B = self._pt(a), self._pt(b)
        return self.wire(A, (B[0], A[1]), B)

    def vh(self, a, b):
        A, B = self._pt(a), self._pt(b)
        return self.wire(A, (A[0], B[1]), B)

    def label(self, name, at, rot=0, justify=None):
        self.labels.append((name, self._pt(at), rot, justify))

    def hlabel(self, name, at, shape='input', rot=180):
        self.hlabels.append((name, self._pt(at), shape, rot))

    def power(self, psym, at, rot=0, n=[0]):
        n[0] += 1
        at = self._pt(at)
        prt = self.place(psym, f'#PWR{self.page}{n[0]:03d}' if psym.name != 'PWR_FLAG' else f'#FLG{self.page}{n[0]:03d}', psym.name, at, rot)
        prt.is_power = True
        return prt

    def nc(self, at):
        self.ncs.append(self._pt(at))

    def text(self, s, at, size=1.27, bold=False, justify='left bottom', color=None):
        self.texts.append((s, rnd(at), size, bold, justify, color))

    def rect(self, a, b, dash=True, width=0.15):
        self.rects.append((rnd(a), rnd(b), dash, width))

    def line(self, a, b, dash=True):
        self.lines.append((rnd(a), rnd(b), dash))

    def block(self, a, b, title):
        self.rect(a, b)
        self.text(title, (a[0] + 1.5, a[1] + 4.2), size=2.2, bold=True)

    # ---- output ----------------------------------------------------------
    def _split_and_junction(self):
        pts = set()
        for a, b in self.wires:
            pts.add(a); pts.add(b)
        for prt in self.parts:
            for n in prt.pins():
                pts.add(prt.p(n))
        for l in self.labels:
            pts.add(l[1])
        for l in self.hlabels:
            pts.add(l[1])
        segs = []
        for a, b in self.wires:
            inner = [q for q in pts if q != a and q != b and _on(a, b, q)]
            inner.sort(key=lambda q: (q[0] - a[0]) ** 2 + (q[1] - a[1]) ** 2)
            chain = [a] + inner + [b]
            segs += [(u, v) for u, v in zip(chain, chain[1:]) if u != v]
        segs = list(dict.fromkeys((min(s), max(s)) for s in segs))
        deg = collections.Counter()
        for a, b in segs:
            deg[a] += 1; deg[b] += 1
        pinpts = collections.Counter()
        for prt in self.parts:
            for n in prt.pins():
                pinpts[prt.p(n)] += 1
        junc = [q for q in deg if deg[q] + pinpts.get(q, 0) >= 3]
        return segs, junc

    def sexpr(self):
        o = [f'(kicad_sch (version 20250114) (generator "eeschema") (generator_version "9.0") (uuid "{self.uuid}") (paper "{self.paper}")']
        P = self.project
        o.append(f'(title_block (title "{self.title}") (date "{P.date}") (rev "{P.rev}") (company "{P.company}") '
                 f'(comment 1 "{P.name}"))')
        o.append('(lib_symbols')
        for s in self.syms.values():
            o.append(s.sexpr(libprefix=P.libname(s) + ':'))
        o.append(')')
        segs, junc = self._split_and_junction()
        for q in junc:
            o.append(f'(junction (at {f(q[0])} {f(q[1])}) (diameter 0) (color 0 0 0 0) (uuid "{uid(self.filename, "j", q)}"))')
        for q in self.ncs:
            o.append(f'(no_connect (at {f(q[0])} {f(q[1])}) (uuid "{uid(self.filename, "nc", q)}"))')
        for a, b in segs:
            o.append(f'(wire (pts (xy {f(a[0])} {f(a[1])}) (xy {f(b[0])} {f(b[1])})) (stroke (width 0) (type default)) (uuid "{uid(self.filename, "w", a, b)}"))')
        for a, b, dash, w in self.rects:
            o.append(f'(rectangle (start {f(a[0])} {f(a[1])}) (end {f(b[0])} {f(b[1])}) (stroke (width {f(w)}) (type {"dash" if dash else "solid"})) (fill (type none)) (uuid "{uid(self.filename, "r", a, b)}"))')
        for a, b, dash in self.lines:
            o.append(f'(polyline (pts (xy {f(a[0])} {f(a[1])}) (xy {f(b[0])} {f(b[1])})) (stroke (width 0.15) (type {"dash" if dash else "solid"})) (uuid "{uid(self.filename, "pl", a, b)}"))')
        for i, (s, at, size, bold, just, color) in enumerate(self.texts):
            s2 = s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
            col = f' (color {color})' if color else ''
            o.append(f'(text "{s2}" (exclude_from_sim no) (at {f(at[0])} {f(at[1])} 0) (effects (font (size {f(size)} {f(size)}){" (bold yes)" if bold else ""}{col}) (justify {just})) (uuid "{uid(self.filename, "t", i, s[:20])}"))')
        for name, at, rot, just in self.labels:
            j = just or ('left bottom' if rot in (0, 90) else 'right bottom')
            o.append(f'(label "{name}" (at {f(at[0])} {f(at[1])} {rot}) (effects (font (size 1.27 1.27)) (justify {j})) (uuid "{uid(self.filename, "l", name, at)}"))')
        for name, at, shape, rot in self.hlabels:
            j = 'right' if rot in (180, 270) else 'left'
            o.append(f'(hierarchical_label "{name}" (shape {shape}) (at {f(at[0])} {f(at[1])} {rot}) (effects (font (size 1.27 1.27)) (justify {j})) (uuid "{uid(self.filename, "hl", name, at)}"))')
        for prt in self.parts:
            o.append(self._symbol(prt))
        for sh in self.subsheets:
            o.append(sh)
        if self.path == '':
            o.append('(sheet_instances (path "/" (page "1")))')
        o.append('(embedded_fonts no))')
        return '\n'.join(o) + '\n'

    def _symbol(self, prt):
        P, s = self.project, prt.sym
        power = getattr(prt, 'is_power', False)
        mir = f' (mirror {prt.mirror})' if prt.mirror else ''
        o = [f'(symbol (lib_id "{P.libname(s)}:{s.name}") (at {f(prt.at[0])} {f(prt.at[1])} {prt.rot}){mir} (unit {prt.unit}) '
             f'(exclude_from_sim no) (in_bom {"no" if power else "yes"}) (on_board {"no" if power else "yes"}) (dnp no) '
             f'(uuid "{uid(self.filename, "sym", prt.ref, prt.unit)}")']
        # field positions
        xs, ys = [], []
        for pin in s.units[prt.unit - 1].pins:
            q = prt.p(pin.number); xs.append(q[0]); ys.append(q[1])
        if power:
            vy = getattr(s, 'value_y', 3.5)
            d = xf(prt.rot, None, 0, vy)
            ra, va = (prt.at[0], prt.at[1]), (prt.at[0] + d[0], prt.at[1] + d[1])
            rj = vj = ''
            pfa = 0
            if prt.rot in (90, 270):     # sideways port: keep its name upright, beside the arrow
                pfa = 90
                left = d[0] < 0
                if prt.rot == 90:
                    left = not left
                vj = ' (justify right)' if left else ' (justify left)'
        else:
            J = {'l': ' (justify left)', 'r': ' (justify right)', 'c': ''}
            r3 = prt.ref_at or (2.54, -2.54, 'l')
            v3 = prt.val_at or (2.54, 2.54, 'l')
            ra = (prt.at[0] + r3[0], prt.at[1] + r3[1])
            va = (prt.at[0] + v3[0], prt.at[1] + v3[1])
            rj, vj = J[r3[2] if len(r3) > 2 else 'l'], J[v3[2] if len(v3) > 2 else 'l']
        fa = 0
        if not power:
            # KiCad draws field text turned and mirrored with the symbol: keep it upright and on the side asked for
            fa = 90 if prt.rot in (90, 270) else 0
            flip = (prt.rot in (90, 180)) != (prt.mirror == ('y' if prt.rot in (0, 180) else 'x'))
            if FLIPTEST is not None:
                flip = FLIPTEST(prt)
            if flip:
                sw = {' (justify left)': ' (justify right)', ' (justify right)': ' (justify left)', '': ''}
                rj, vj = sw[rj], sw[vj]
        hide_ref = ' (hide yes)' if power else ''
        hide_val = ' (hide yes)' if prt.hide_value else ''
        o.append(f'(property "Reference" "{prt.ref}" (at {f(ra[0])} {f(ra[1])} {fa}) (effects (font (size 1.27 1.27)){rj}{hide_ref}))')
        if power:
            fa = pfa
        o.append(f'(property "Value" "{prt.value}" (at {f(va[0])} {f(va[1])} {fa}) (effects (font (size 1.27 1.27)){vj}{hide_val}))')
        for k, v in s.props.items():
            if k in ('Reference', 'Value'):
                continue
            v = prt.fields.get(k, v)
            o.append(f'(property "{k}" "{v}" (at {f(prt.at[0])} {f(prt.at[1])} 0) (effects (font (size 1.27 1.27)) (hide yes)))')
        for k, v in prt.fields.items():
            if k not in s.props:
                o.append(f'(property "{k}" "{v}" (at {f(prt.at[0])} {f(prt.at[1])} 0) (effects (font (size 1.27 1.27)) (hide yes)))')
        for pin in s.units[prt.unit - 1].pins:
            o.append(f'(pin "{pin.number}" (uuid "{uid(self.filename, "pin", prt.ref, pin.number)}"))')
        o.append(f'(instances (project "{P.name}" (path "{self.path or "/" + P.root.uuid}" (reference "{prt.ref}") (unit {prt.unit}))))')
        o.append(')')
        return '\n'.join(o)


def _on(a, b, q):
    if abs(a[0] - b[0]) < 1e-6:
        return abs(q[0] - a[0]) < 1e-6 and min(a[1], b[1]) - 1e-6 < q[1] < max(a[1], b[1]) + 1e-6
    return abs(q[1] - a[1]) < 1e-6 and min(a[0], b[0]) - 1e-6 < q[0] < max(a[0], b[0]) + 1e-6


class Project:
    def __init__(self, name, date, rev, company=''):
        self.name, self.date, self.rev, self.company = name, date, rev, company
        self.sheets, self.root = [], None

    def libname(self, sym):
        return 'voice' if sym.power else 'GS'

    def sheet(self, name, filename, title, paper='A3'):
        sh = Sheet(self, name, filename, title, paper, page=len(self.sheets) + 1)
        if not self.sheets:
            self.root = sh; sh.path = ''
        self.sheets.append(sh)
        return sh

    def add_subsheet(self, child, at, size, pins):
        """pins: list of (name, shape, side, offset) -> returns {name: (x, y)} connection points on the root sheet"""
        root = self.root
        su = uid('sheetsym', child.filename)
        child.path = f'/{root.uuid}/{su}'
        x, y = at; w, h = size
        o = [f'(sheet (at {f(x)} {f(y)}) (size {f(w)} {f(h)}) (exclude_from_sim no) (in_bom yes) (on_board yes) (dnp no) '
             f'(stroke (width 0.25) (type solid)) (fill (color 255 255 194 1.0)) (uuid "{su}")',
             f'(property "Sheetname" "{child.name}" (at {f(x)} {f(y - 1.0)} 0) (effects (font (size 2 2) (bold yes)) (justify left bottom)))',
             f'(property "Sheetfile" "{child.filename}" (at {f(x)} {f(y + h + 0.8)} 0) (effects (font (size 1.27 1.27)) (justify left top)))']
        pos = {}
        for name, shape, side, off in pins:
            px, py, ang, just = (x, y + off, 180, 'left') if side == 'L' else (x + w, y + off, 0, 'right')
            pos[name] = rnd((px, py))
            o.append(f'(pin "{name}" {shape} (at {f(px)} {f(py)} {ang}) (uuid "{uid("sheetpin", child.filename, name)}") (effects (font (size 1.27 1.27)) (justify {just})))')
        o.append(f'(instances (project "{self.name}" (path "/{root.uuid}" (page "{child.page}"))))')
        o.append(')')
        root.subsheets.append('\n'.join(o))
        return pos

    def write(self, outdir):
        import os
        for sh in self.sheets:
            with open(os.path.join(outdir, sh.filename), 'w') as fo:
                fo.write(sh.sexpr())
