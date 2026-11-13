"""Shared drawing helpers: grid, part lookup in the library by value, standard placements."""
import json, glob, os, re
import gslib, kisch

u = 2.54  # drawing unit: 100 mil. Positions below are written in these units.


def P(x, y):
    return (round(x * u, 4), round(y * u, 4))


# ------------------------------------------------------------------ library search
_idx = None


def _index():
    global _idx
    if _idx is None:
        _idx = []
        for pj in glob.glob(os.path.join(gslib.PARTS, '*', 'part.json')):
            d = json.load(open(pj)); pr = d.get('params') or {}
            if pr.get('kind') in ('resistor', 'capacitor'):
                _idx.append((d['mpn'], d.get('jlc_package') or d.get('package'), pr, bool(d.get('jlcpcb_basic_part'))))
    return _idx


def _num(s):
    m = re.fullmatch(r'([\d.]+)\s*([RkMpnuµ]?)', s)
    return float(m.group(1)) * {'': 1, 'R': 1, 'k': 1e3, 'M': 1e6, 'p': 1e-12, 'n': 1e-9, 'u': 1e-6, 'µ': 1e-6}[m.group(2)]


def find_r(val, pkg='0603'):
    """1 % thick-film chip resistor of this value from the library (basic JLC parts first)."""
    v = _num(val)
    c = [(not b, m) for m, p, pr, b in _index() if pr['kind'] == 'resistor' and p == pkg
         and abs(pr.get('resistance', -1) - v) <= 1e-6 * max(v, 1) and pr.get('tolerance') == 1.0 and pr.get('technology') == 'thick_film']
    if not c:
        raise KeyError(f'no {pkg} 1% resistor {val} in the parts library')
    return sorted(c)[0][1]


def find_c(val, diel, pkg='0603', vmin=10):
    v = _num(val)
    c = [(not b, pr.get('voltage', 0), m) for m, p, pr, b in _index() if pr['kind'] == 'capacitor' and p == pkg
         and abs(pr.get('capacitance', -1) - v) <= 1e-3 * v and pr.get('dielectric') == diel and (pr.get('voltage') or 0) >= vmin]
    if not c:
        raise KeyError(f'no {pkg} {diel} capacitor {val} >= {vmin} V in the parts library')
    return sorted(c)[0][2]


_sym = {}


def sym(mpn):
    if mpn not in _sym:
        _sym[mpn] = gslib.build(mpn)
    return _sym[mpn]


PWR = gslib.power_symbols()


class Draw:
    """Placement idioms on one sheet. Two-pin parts: rot 0 = horizontal, pin 1 left; rot 270 = vertical, pin 1 on top."""

    def __init__(self, sh):
        self.sh = sh

    def _two(self, mpn, ref, val, at, rot, pin_at, lab):
        p1 = sym(mpn).pin('1')[1]; p2 = sym(mpn).pin('2')[1]
        if abs(p1.x - p2.x) < 1e-6:        # a few library symbols are drawn standing up: lay them down first
            rot = (rot + (90 if p1.y > p2.y else 270)) % 360
            flipped = True
        else:
            flipped = p1.x > p2.x          # ... or with pin 1 on the right
            if flipped:
                rot = (rot + 180) % 360
        if lab is None:
            lab = 'h' if (rot in (0, 180)) != (abs(p1.x - p2.x) < 1e-6) else 'v'
        if lab is None:
            lab = 'h' if rot in (0, 180) else 'v'
        ra, va = {'h': ((0, -1.9, 'c'), (0, 2.1, 'c')), 'v': ((1.6, -1.1, 'l'), (1.6, 1.3, 'l')),
                  'vl': ((-1.6, -1.1, 'r'), (-1.6, 1.3, 'r')), 'ha': ((0, -4.3, 'c'), (0, -2.1, 'c')),
                  'hb': ((0, 2.1, 'c'), (0, 4.3, 'c'))}[lab]
        prt = self.sh.place(sym(mpn), ref, val, P(*at), rot, pin_at=pin_at)
        if pin_at is not None:  # label offsets are relative to the body centre
            c = ((prt.p('1')[0] + prt.p('2')[0]) / 2 - prt.at[0], (prt.p('1')[1] + prt.p('2')[1]) / 2 - prt.at[1])
            ra, va = (ra[0] + c[0], ra[1] + c[1], ra[2]), (va[0] + c[0], va[1] + c[1], va[2])
        prt.ref_at, prt.val_at = ra, va
        return prt

    def R(self, ref, val, at, rot=0, pin_at=None, lab=None, note=''):
        return self._two(find_r(val), ref, val + note, at, rot, pin_at, lab)

    def C(self, ref, val, at, rot=270, diel='X7R', pkg='0603', vmin=10, pin_at=None, lab=None):
        shown = val + (' C0G' if diel == 'C0G' else '')
        prt = self._two(find_c(val, diel, pkg, vmin), ref, shown, at, rot, pin_at, lab)
        if rot in (0, 180):  # plates stand taller than a resistor body
            prt.ref_at = (prt.ref_at[0], prt.ref_at[1] - 1.1, prt.ref_at[2])
            if prt.val_at[1] > 0:
                prt.val_at = (prt.val_at[0], prt.val_at[1] + 1.0, prt.val_at[2])
        return prt

    def D(self, mpn, ref, at, rot=0, pin_at=None, lab=None, value=None):
        prt = self._two(mpn, ref, value or mpn, at, rot, pin_at, lab)
        if rot in (0, 180):  # taller body than a chip resistor
            prt.ref_at = (prt.ref_at[0], prt.ref_at[1] - 0.9, prt.ref_at[2]); prt.val_at = (prt.val_at[0], prt.val_at[1] + 0.6, prt.val_at[2])
        return prt

    def part(self, mpn, ref, at, rot=0, mirror=None, unit=1, value=None, ref_at=None, val_at=None, pin_at=None, hide_value=False):
        return self.sh.place(sym(mpn), ref, value, P(*at), rot, mirror, unit, ref_at=ref_at, val_at=val_at, pin_at=pin_at, hide_value=hide_value)

    def pwr(self, name, at, rot=0):
        return self.sh.power(PWR[name], at if isinstance(at[0], kisch.Part) else P(*at), rot)

    def gnd(self, at):
        return self.pwr('GND', at)

    def w(self, *pts):
        return self.sh.wire(*[p if isinstance(p[0], kisch.Part) else P(*p) for p in pts])

    def lab(self, name, at, rot=0):
        self.sh.label(name, at if isinstance(at[0], kisch.Part) else P(*at), rot)

    def hl(self, name, at, shape='input', rot=180):
        self.sh.hlabel(name, at if isinstance(at[0], kisch.Part) else P(*at), shape, rot)

    def nc(self, at):
        self.sh.nc(at if isinstance(at[0], kisch.Part) else P(*at))

    def t(self, s, at, size=1.27, bold=False, color=None):
        self.sh.text(s, P(*at), size, bold, color=color)

    def block(self, a, b, title):
        self.sh.block(P(*a), P(*b), title)

    def xy(self, part, pin):
        q = part.p(pin)
        return (q[0] / u, q[1] / u)

    # vertical two-pin part hanging from a point down to a ground symbol
    def c_gnd(self, ref, val, top, **kw):
        c = self.C(ref, val, top, 270, pin_at='1', **kw)
        self.gnd((c, '2'))
        return c

    def r_gnd(self, ref, val, top, **kw):
        r = self.R(ref, val, top, 270, pin_at='1', **kw)
        self.gnd((r, '2'))
        return r


# pin numbers by function
OTA = {1: dict(abc='16', p='14', n='13', out='12', db='15'), 2: dict(abc='1', p='3', n='4', out='5', db='2')}
OPA = {1: dict(p='3', n='2', out='1', vp='8', vn='4'), 2: dict(p='5', n='6', out='7')}
FET = dict(g='1', s='2', d='3')        # AO3401A
REF431 = dict(r='1', k='2', a='3')     # CJ431
PNP2 = {1: dict(b='2', c='3', e='4'), 2: dict(b='1', c='6', e='5')}   # DMMT3906W units
BJT = dict(b='1', e='2', c='3')                                         # MMBT3904 / MMBT3906


def trimmer_rheostat(d, ref, top, note='10k', gnd=True):
    """3314J as a variable resistor hanging from `top`: pin 1 on top, wiper tied to pin 3, pin 3 to ground."""
    rv = d.part('3314J-1-103E', ref, top, pin_at='1', value=note, ref_at=(3.2, -1.2, 'l'), val_at=(3.2, 1.2, 'l'))
    x3, y3 = d.xy(rv, '3'); xw, yw = d.xy(rv, '2')
    d.w((rv, '2'), (xw, y3), (rv, '3'))
    if gnd:
        d.gnd((rv, '3'))
    return rv


def decouple(d, ref, at, rail='VCC', val='100n'):
    """rail symbol - capacitor - ground, standing alone next to its IC"""
    x, y = at
    d.pwr(rail, (x, y))
    c = d.C(ref, val, (x, y), 270, pin_at='1')
    d.gnd((c, '2'))
    return c
