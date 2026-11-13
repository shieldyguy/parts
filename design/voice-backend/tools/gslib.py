"""KiCad symbols for this project, built from the parts library's part.json records.

The part folder is the source (parts/README.md). The stock kicad/GS.kicad_sym draws
every unit of a multi-unit part on top of each other, so a dual op-amp or the LM13700
cannot be placed from it. This builds the same symbols with the units split the way
part.json's `units` block says (EasyEDA owner ids, or a donor part's drawing with the
unit's own pin numbers), and keeps the stock library's properties (Value, Footprint,
LCSC, MPN) untouched, so symbol, footprint and 3D model stay the part's own.
"""
import json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
PARTS = os.path.join(ROOT, 'parts')
K = 0.254  # mm per EasyEDA unit


def partdir(mpn):
    return mpn.replace('/', '_').replace(' ', '_')


def load(mpn):
    with open(os.path.join(PARTS, partdir(mpn), 'part.json')) as f:
        return json.load(f)


_gs = None


def gs_props(symname):
    """Properties of the symbol as the stock GS.kicad_sym carries them."""
    global _gs
    if _gs is None:
        _gs = open(os.path.join(ROOT, 'kicad', 'GS.kicad_sym')).read()
    i = _gs.index(f'\n\t(symbol "{symname}"')
    j = _gs.find('\n\t(symbol "', i + 10)
    blk = _gs[i:j if j > 0 else len(_gs)]
    props = dict(re.findall(r'\(property "([^"]+)" "((?:[^"\\]|\\.)*)"', blk))
    # the body graphics as already converted (arcs included): contents of the <name>_0_1 sub-symbol
    k = blk.find(f'(symbol "{symname}_0_1"')
    gfx = []
    if k >= 0:
        depth, start, items, inq = 0, None, [], False
        for n in range(k, len(blk)):
            c = blk[n]
            if c == '"' and blk[n - 1] != '\\':
                inq = not inq          # part names carry parentheses: B2B-PH-K-S(LF)(SN)
            if inq:
                continue
            if c == '(':
                depth += 1
                if depth == 2:
                    start = n
            elif c == ')':
                depth -= 1
                if depth == 1 and start is not None:
                    items.append(re.sub(r'\s+', ' ', blk[start:n + 1])); start = None
                if depth == 0:
                    break
        gfx = items
    flags = dict(hide_numbers='(pin_numbers' in blk.split('(property')[0],
                 hide_names=bool(re.search(r'\(pin_names[^)]*\)?\s*\(hide yes\)', blk.split('(property')[0])))
    flags['gfx'] = gfx
    return props, flags


ANG = {'left': 0, 'right': 180, 'up': 270, 'down': 90}
ETYPE = {'output': 'output'}


def f(v):
    s = f'{v:.4f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


class Pin:
    def __init__(self, number, name, x, y, angle, length, etype, show_name=True):
        self.number, self.name, self.x, self.y = str(number), name, x, y
        self.angle, self.length, self.etype, self.show_name = angle, length, etype, show_name


class Unit:
    def __init__(self):
        self.pins, self.gfx = [], []  # gfx: s-expr strings in symbol coordinates


class Sym:
    """One library symbol: name, properties, units (index 0 = unit 1)."""

    def __init__(self, name, props, units, hide_numbers=False, hide_names=False, power=False):
        self.name, self.props, self.units = name, props, units
        self.hide_numbers, self.hide_names, self.power = hide_numbers, hide_names, power

    def pin(self, number):
        for ui, u in enumerate(self.units):
            for p in u.pins:
                if p.number == str(number):
                    return ui + 1, p
        raise KeyError(f'{self.name}: no pin {number}')

    def sexpr(self, libprefix=''):
        o = [f'(symbol "{libprefix}{self.name}"']
        if self.power:
            o.append('(power)')
        if self.hide_numbers:
            o.append('(pin_numbers (hide yes))')
        o.append('(pin_names (offset 0.254)' + (' (hide yes)' if self.hide_names else '') + ')')
        o.append('(exclude_from_sim no) (in_bom yes) (on_board yes)')
        for k, v in self.props.items():
            hide = '' if k in ('Reference', 'Value') else ' (hide yes)'
            o.append(f'(property "{k}" "{v}" (at 0 0 0) (effects (font (size 1.27 1.27)){hide}))')
        for ui, u in enumerate(self.units):
            o.append(f'(symbol "{self.name}_{ui + 1}_1"')
            o += u.gfx
            for p in u.pins:
                nm = p.name if p.show_name else ''
                o.append(f'(pin {p.etype} line (at {f(p.x)} {f(p.y)} {p.angle}) (length {f(p.length)}) '
                         f'(name "{nm}" (effects (font (size 1.27 1.27)))) '
                         f'(number "{p.number}" (effects (font (size 1.27 1.27)))))')
            o.append(')')
        o.append(')')
        return '\n'.join(o)


def _stroke(w=K):
    return f'(stroke (width {f(w)}) (type default)) (fill (type none))'


def _gfx(sy, owner=None):
    out = []
    sel = lambda g: owner is None or g.get('owner_part_id', 1) == owner
    for r in sy.get('rectangles', []):
        if sel(r):
            out.append(f"(rectangle (start {f(r['x'] * K)} {f(-r['y'] * K)}) "
                       f"(end {f((r['x'] + r['width']) * K)} {f(-(r['y'] + r['height']) * K)}) {_stroke()})")
    for pl in sy.get('polylines', []):
        if sel(pl):
            pts = ' '.join(f'(xy {f(x * K)} {f(-y * K)})' for x, y in pl['points'])
            out.append(f'(polyline (pts {pts}) {_stroke()})')
    for ln in sy.get('lines', []):
        if sel(ln):
            out.append(f"(polyline (pts (xy {f(ln['x1'] * K)} {f(-ln['y1'] * K)}) "
                       f"(xy {f(ln['x2'] * K)} {f(-ln['y2'] * K)})) {_stroke()})")
    for c in sy.get('circles', []):
        if sel(c):
            out.append(f"(circle (center {f(c['cx'] * K)} {f(-c['cy'] * K)}) (radius {f(c['radius'] * K)}) {_stroke()})")
    if any(sel(a) for a in sy.get('arcs', [])) or any(sel(t) for t in sy.get('text', [])):
        raise NotImplementedError('arc/text graphics')
    return out


def _pins(sy, owner=None, renumber=None):
    out = []
    for p in sy['pins']:
        if owner is not None and p.get('owner_part_id', 1) != owner:
            continue
        num = p['number']
        if renumber is not None:
            num = renumber[p['name']]
        out.append(Pin(num, p['name'], p['x'] * K, -p['y'] * K, ANG[p['orientation']], p['length'] * K,
                       ETYPE.get(p['electrical_type'], 'passive'), p.get('show_name', True)))
    return out


def build(mpn):
    d = load(mpn)
    name = partdir(mpn) if False else None
    # the stock library names the symbol after the part folder for slashed MPNs
    for cand in (mpn, partdir(mpn), mpn.replace(':', '_')):
        try:
            props, flags = gs_props(cand)
            name = cand
            break
        except ValueError:
            continue
    if name is None:
        raise KeyError(f'{mpn} not in GS.kicad_sym')
    props.pop('ki_keywords', None)
    sy, units = d['symbol'], []
    ub = d.get('units') or {}
    if ub.get('source') == 'easyeda':
        for u in ub['list']:
            U = Unit(); U.gfx = _gfx(sy, u['owner']); U.pins = _pins(sy, u['owner']); units.append(U)
    elif ub.get('source') == 'donor':
        dsy = load(ub['donor'])['symbol']
        for u in ub['list']:
            U = Unit(); U.gfx = _gfx(dsy); U.pins = _pins(dsy, renumber=u['pins'])
            for p in U.pins:
                p.show_name = False
            units.append(U)
        flags['hide_numbers'] = False
    else:
        U = Unit(); U.gfx = flags['gfx']; U.pins = _pins(sy); units.append(U)
    return Sym(name, props, units, flags['hide_numbers'], flags['hide_names'])


# ---- project-local symbols: power ports and the power flag (library nickname "voice") ----
def _port(name, style):
    U = Unit()
    if style == 'gnd':
        U.gfx = [f'(polyline (pts (xy 0 0) (xy 0 -1.27) (xy 1.27 -1.27) (xy 0 -2.54) (xy -1.27 -1.27) (xy 0 -1.27)) {_stroke(0)})']
        vy = -3.81
    elif style == 'up':
        U.gfx = [f'(polyline (pts (xy -0.762 1.27) (xy 0 2.54)) {_stroke(0)})',
                 f'(polyline (pts (xy 0 2.54) (xy 0.762 1.27)) {_stroke(0)})',
                 f'(polyline (pts (xy 0 0) (xy 0 2.54)) {_stroke(0)})']
        vy = 3.556
    elif style == 'down':
        U.gfx = [f'(polyline (pts (xy 0.762 -1.27) (xy 0 -2.54) (xy -0.762 -1.27) (xy 0.762 -1.27)) {_stroke(0)})',
                 f'(polyline (pts (xy 0 0) (xy 0 -1.27)) {_stroke(0)})']
        vy = -3.556
    elif style == 'flag':
        U.gfx = [f'(polyline (pts (xy 0 0) (xy 0 1.27) (xy -1.016 1.905) (xy 0 2.54) (xy 1.016 1.905) (xy 0 1.27)) {_stroke(0)})']
        vy = 3.81
    et = 'power_out' if style == 'flag' else 'power_in'
    p = Pin('1', name if style != 'flag' else 'pwr', 0, 0, 90 if style != 'gnd' and style != 'down' else 270, 0, et)
    U.pins = [p]
    props = {'Reference': '#FLG' if style == 'flag' else '#PWR', 'Value': name, 'Footprint': '', 'Datasheet': '',
             'Description': 'power flag: tells ERC this net is driven' if style == 'flag' else f'power port, global net {name}'}
    s = Sym(name, props, [U], hide_numbers=True, hide_names=True, power=True)
    s.value_y = vy
    return s


def power_symbols():
    return {n: _port(n, st) for n, st in (('GND', 'gnd'), ('+5V', 'up'), ('-5V', 'down'), ('VREF', 'up'),
                                         ('VBAT', 'up'), ('PWR_FLAG', 'flag'))}


def write_lib(path, syms, generator='voice-backend/tools/gslib.py'):
    with open(path, 'w') as fo:
        fo.write(f'(kicad_symbol_lib\n(version 20241209)\n(generator "{generator}")\n(generator_version "1")\n')
        for s in syms:
            fo.write(s.sexpr() + '\n')
        fo.write(')\n')
