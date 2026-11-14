"""Stand-in for `sim` until sch runs here: reads docs/voice-backend.txt (the circuit file) and writes an ngspice deck.
Parts are modelled by MPN, as tools' sim does: the filed LM13700 model, generic transistors/diodes, a 1 MHz op amp."""
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
CIRCUIT = os.path.join(HERE, '..', 'docs', 'voice-backend.txt')

def num(v):
    m = re.match(r'([\d.]+)\s*([kMpnuµ]?)', v.replace('Ω', '').replace('F', ''))
    return float(m.group(1)) * {'': 1, 'k': 1e3, 'M': 1e6, 'p': 1e-12, 'n': 1e-9, 'u': 1e-6, 'µ': 1e-6}[m.group(2)]

def parse(path=CIRCUIT):
    parts, pin = {}, {}
    for line in open(path):
        line = line.split('#')[0].split()
        if not line: continue
        if line[0] == 'part':
            ref, mpn = line[1], line[2]
            val = next((w for w in line[3:] if '=' not in w), '')
            parts[ref] = (mpn, val)
        elif line[0] == 'net':
            net = re.sub(r'^(SVF|EXPO|POWERIN)_', '', line[1]); net = {'VCA_INP': 'INP', 'VCA_INN': 'INN'}.get(net, net)   # the pasted blocks' prefixes
            for node in line[2:]:
                r, p = node.split('.'); p = {'B': '1', 'E': '2', 'C': '3'}.get(p, p)
                pkg = r[:-1] if re.fullmatch(r'U\d+[A-E]', r) else r
                pin[(pkg, p)] = 'gnd0' if line[1] == 'GND' else net.lower()
    return parts, pin

def deck(pots=None, vbat=3.6, temp=27, mismatch=None, gbw=1e6, edits=None):
    parts, pin = parse(); pots = dict({'RV1': 0.5, 'RV2': 0.0, 'RV4': 0.0, 'RV3': 0.5}, **(pots or {})); mismatch = mismatch or {}
    N = lambda r, p: '0' if pin.get((r, str(p))) == 'gnd0' else pin.get((r, str(p)), f'nc_{r}_{p}')
    o = ['* voice back end, from docs/voice-backend.txt', '.include models.lib', f'.temp {temp}', f'VCELL bat 0 {vbat}']
    done = set()
    for ref, (mpn, val) in parts.items():
        pkg = ref[:-1] if re.fullmatch(r'U\d+[A-E]', ref) else ref
        if pkg in done: continue
        done.add(pkg)
        if (edits or {}).get(pkg): val = (edits or {})[pkg]
        if mpn in ('RK09L1140A2U', '3362P-1-504'):
            tot = 500e3 if mpn.startswith('3362') else 10e3; x = min(max(pots[pkg], 1e-4), 1 - 1e-4)
            o += [f'R{pkg}a {N(pkg,1)} {N(pkg,2)} {tot*x:g}', f'R{pkg}b {N(pkg,2)} {N(pkg,3)} {tot*(1-x):g}']
        elif pkg[0] == 'R': o.append(f'{pkg} {N(pkg,1)} {N(pkg,2)} {num(val):g}')
        elif pkg[0] == 'C': o.append(f'{pkg} {N(pkg,1)} {N(pkg,2)} {num(val):g}')
        elif mpn == 'BAT54WS': o.append(f'{pkg} {N(pkg,2)} {N(pkg,1)} DBAT54')
        elif mpn == '1N4148WS': o.append(f'{pkg} {N(pkg,2)} {N(pkg,1)} D4148')
        elif mpn == 'MMBT3906': o.append(f'{pkg} {N(pkg,3)} {N(pkg,1)} {N(pkg,2)} Q3906')
        elif mpn.startswith('MMBT3904'): o.append(f'{pkg} {N(pkg,3)} {N(pkg,1)} {N(pkg,2)} Q3904')
        elif mpn == 'AO3401A': o.append(f'M{pkg} {N(pkg,3)} {N(pkg,1)} {N(pkg,2)} {N(pkg,2)} PAO3401'); o.append(f'DB{pkg} {N(pkg,3)} {N(pkg,2)} D4148')   # body diode: drain (cell side) to source
        elif mpn == 'CJ431': o.append(f'B{pkg} {N(pkg,2)} {N(pkg,3)} I = V({N(pkg,1)},{N(pkg,3)}) > 2.5 ? (V({N(pkg,1)},{N(pkg,3)}) - 2.5) * 5 : 0')
        elif mpn == 'TLV9002IDDFR':
            o += [f'X{pkg}A {N(pkg,3)} {N(pkg,2)} {N(pkg,1)} {N(pkg,8)} {N(pkg,4)} OPA gbw={gbw:g}', f'X{pkg}B {N(pkg,5)} {N(pkg,6)} {N(pkg,7)} {N(pkg,8)} {N(pkg,4)} OPA gbw={gbw:g}']
        elif mpn == 'LM13700MX/NOPB':
            for u, (abc, inp, inn, out, db) in (('A', (16, 14, 13, 12, 15)), ('B', (1, 3, 4, 5, 2))):
                o.append(f'X{pkg}{u} {N(pkg,abc)} {N(pkg,inp)} {N(pkg,inn)} {N(pkg,out)} {N(pkg,11)} {N(pkg,6)} {N(pkg,db)} OTA13700M a4={mismatch.get(pkg+u,1.0):g}')
                o += [f'CS{pkg}{u}{k} {N(pkg,p)} 0 5p' for k, p in enumerate((inp, inn, out))]
            o += [f'RNC{pkg}{p} {N(pkg,p)} 0 1g' for p in (16, 1, 15, 2, 9, 8, 10, 7)]
        elif pkg[0] == 'J': continue
        else: raise KeyError(f'{pkg} {mpn}')
    return '\n'.join(o) + '\n'

if __name__ == '__main__':
    print(deck())
