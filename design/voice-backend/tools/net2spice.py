"""KiCad netlist -> ngspice deck, so what is simulated is what is drawn.

Reads the netlist kicad-cli exports from the schematic and maps each part to a model by its MPN.
Everything is taken from the drawing, the regulator included: the only source in the deck is the
cell on J1. Every resistor, capacitor, transistor, op-amp half and LM13700 half comes from the netlist.
"""
import re, subprocess, os

HERE = os.path.dirname(os.path.abspath(__file__))
PRJ = os.path.abspath(os.path.join(HERE, '..'))


def export_netlist(out):
    env = dict(os.environ, GS_LIB=os.path.join(PRJ, '..', '..', 'kicad'))
    subprocess.run(['kicad-cli', 'sch', 'export', 'netlist', '--format', 'kicadsexpr', '-o', out,
                    os.path.join(PRJ, 'voice-backend.kicad_sch')], check=True, capture_output=True, env=env)
    return out


def parse(netfile):
    s = open(netfile).read()
    comps = {}
    for blk in s.split('(comp (ref ')[1:]:
        ref = re.match(r'"([^"]+)"', blk).group(1)
        val = re.search(r'\(value "([^"]*)"', blk).group(1)
        mpn = re.search(r'\(property \(name "MPN"\) \(value "([^"]*)"', blk)
        comps[ref] = dict(value=val, mpn=mpn.group(1) if mpn else '')
    nets = {}
    for blk in s.split('(net (code ')[1:]:
        name = re.search(r'\(name "([^"]*)"', blk).group(1)
        for ref, pin in re.findall(r'\(node \(ref "([^"]+)"\) \(pin "([^"]+)"\)', blk):
            nets[(ref, pin)] = name
    return comps, nets


def sp(name):
    if name == 'GND':
        return '0'
    n = re.sub(r'[^A-Za-z0-9_]', '_', name).strip('_')
    return n.lower()


def num(v):
    m = re.match(r'([\d.]+)\s*([RkMpnu]?)', v)
    return float(m.group(1)) * {'': 1, 'R': 1, 'k': 1e3, 'M': 1e6, 'p': 1e-12, 'n': 1e-9, 'u': 1e-6}[m.group(2)]


def deck(netfile, pots=None, trims=None, jumpers=None, mismatch=None, source='LP', gbw=1e6, cstray=8e-12, temp=27, vbat=3.6, title='voice back end'):
    """pots / trims: {ref: fraction 0..1} (pots: 0 = fully CCW). jumpers: {'JP1': True/False}. mismatch: {'U1A': area ratio}."""
    comps, nets = parse(netfile)
    pots = dict({'RV1': 0.5, 'RV7': 0.0, 'RV9': 0.0}, **(pots or {}))
    trims = dict({'RV2': 0.5, 'RV3': 0.5, 'RV4': 0.5, 'RV5': 0.5, 'RV6': 0.5, 'RV8': 0.5}, **(trims or {}))
    jumpers = dict({'JP1': True, 'JP2': True}, **(jumpers or {}))
    mismatch = mismatch or {}
    N = lambda ref, pin: sp(nets.get((ref, str(pin)), f'nc_{ref}_{pin}'))
    o = [f'* {title} -- generated from the KiCad netlist by tools/net2spice.py', '.include models.lib', f'.temp {temp}',
         f'VCELL {N("J1", 1)} 0 {vbat}']
    used_nodes = set()
    for ref in sorted(comps, key=lambda r: (re.match(r'[A-Z#]+', r).group(0), int(re.sub(r'\D', '', r) or 0))):
        c = comps[ref]; mpn = c['mpn']; v = c['value']
        if ref.startswith('#'):
            continue
        if mpn in ('RK09L1140A2U', '3314J-1-103E', '3362P-1-504'):
            tot = 500e3 if mpn.startswith('3362') else 10e3
            x = min(max((pots if mpn.startswith('RK09') else trims)[ref], 1e-4), 1 - 1e-4)
            o.append(f'R{ref}a {N(ref, 1)} {N(ref, 2)} {tot * x:g}')
            o.append(f'R{ref}b {N(ref, 2)} {N(ref, 3)} {tot * (1 - x):g}')
        elif ref.startswith('R'):
            o.append(f'{ref} {N(ref, 1)} {N(ref, 2)} {num(v):g}')
        elif ref.startswith('C'):
            o.append(f'{ref} {N(ref, 1)} {N(ref, 2)} {num(v):g}')
        elif mpn == '1N4148WS':
            o.append(f'{ref} {N(ref, 2)} {N(ref, 1)} D4148')
        elif mpn == 'BAT54WS':
            o.append(f'{ref} {N(ref, 2)} {N(ref, 1)} DBAT54')
        elif mpn == 'AO3401A':      # D 3, G 1, S 2
            o.append(f'M{ref} {N(ref, 3)} {N(ref, 1)} {N(ref, 2)} {N(ref, 2)} PAO3401')
            o.append(f'CG{ref} {N(ref, 1)} {N(ref, 2)} 1n')
        elif mpn == 'CJ431':        # R 1, K 2, A 3: 2.5 V, 0.2 ohm
            o.append(f'B{ref} {N(ref, 2)} {N(ref, 3)} I = V({N(ref, 1)},{N(ref, 3)}) > 2.5 ? (V({N(ref, 1)},{N(ref, 3)}) - 2.5) * 5 : 0')
        elif mpn == 'DMMT3906W-7-F':
            o.append(f'{ref}A {N(ref, 3)} {N(ref, 2)} {N(ref, 4)} Q3906')
            o.append(f'{ref}B {N(ref, 6)} {N(ref, 1)} {N(ref, 5)} Q3906')
        elif mpn == 'MMBT3906':
            o.append(f'{ref} {N(ref, 3)} {N(ref, 1)} {N(ref, 2)} Q3906')
        elif mpn.startswith('MMBT3904'):
            o.append(f'{ref} {N(ref, 3)} {N(ref, 1)} {N(ref, 2)} Q3904')
        elif mpn == 'TLV9002IDDFR':
            o.append(f'X{ref}A {N(ref, 3)} {N(ref, 2)} {N(ref, 1)} {N(ref, 8)} {N(ref, 4)} OPA gbw={gbw:g}')
            o.append(f'X{ref}B {N(ref, 5)} {N(ref, 6)} {N(ref, 7)} {N(ref, 8)} {N(ref, 4)} OPA gbw={gbw:g}')
        elif mpn == 'LM13700MX/NOPB':
            for u_, (abc, inp, inn, out, db) in (('A', (16, 14, 13, 12, 15)), ('B', (1, 3, 4, 5, 2))):
                a4 = mismatch.get(ref + u_, 1.0)
                o.append(f'X{ref}{u_} {N(ref, abc)} {N(ref, inp)} {N(ref, inn)} {N(ref, out)} {N(ref, 11)} {N(ref, 6)} {N(ref, db)} OTA13700M a4={a4:g}')
                for k, pin in enumerate((inp, inn)):       # pin + trace capacitance on the diode nodes
                    o.append(f'CS{ref}{u_}{k} {N(ref, pin)} 0 {cstray:g}')
                o.append(f'CS{ref}{u_}o {N(ref, out)} 0 5p')
        elif mpn == 'PZ254V-11-02P':
            o.append(f'R{ref} {N(ref, 1)} {N(ref, 2)} {1e-3 if jumpers[ref] else 1e12:g}')
        elif mpn == 'PZ254V-11-03P':
            if source in ('LP', 'BP'):   # 'EXT': jumper off, the test bench drives VCA_IN itself
                a, b = (1, 2) if source == 'LP' else (2, 3)
                o.append(f'R{ref} {N(ref, a)} {N(ref, b)} 1m')
        elif mpn in ('61300811121', 'PZ254V-11-04P', 'B2B-PH-K-S(LF)(SN)'):
            continue
        else:
            raise KeyError(f'no model mapping for {ref} ({mpn})')
    return '\n'.join(o) + '\n', comps, nets
