#!/usr/bin/env python3
"""Bill of materials from the KiCad netlist: one row per library part (MPN), with its LCSC id."""
import re, csv, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import net2spice

PRJ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


def main():
    nf = net2spice.export_netlist(os.path.join(PRJ, 'sim', 'voice-backend.net'))
    s = open(nf).read()
    rows = collections.OrderedDict()
    for blk in s.split('(comp (ref ')[1:]:
        ref = re.match(r'"([^"]+)"', blk).group(1)
        val = re.search(r'\(value "([^"]*)"', blk).group(1)
        prop = dict(re.findall(r'\(property \(name "([^"]+)"\) \(value "([^"]*)"', blk))
        fp = re.search(r'\(footprint "([^"]*)"', blk)
        key = prop.get('MPN', val)
        r = rows.setdefault(key, dict(refs=[], value=val, lcsc=prop.get('LCSC', ''), footprint=fp.group(1) if fp else ''))
        r['refs'].append(ref)
    nat = lambda r: (re.match(r'[A-Z]+', r).group(0), int(re.sub(r'\D', '', r)))
    out = sorted(rows.items(), key=lambda kv: nat(sorted(kv[1]['refs'], key=nat)[0]))
    with open(os.path.join(PRJ, 'bom.csv'), 'w', newline='') as fo:
        w = csv.writer(fo)
        w.writerow(['Qty', 'References', 'Value', 'MPN', 'LCSC', 'Footprint'])
        for mpn, r in out:
            w.writerow([len(r['refs']), ' '.join(sorted(r['refs'], key=nat)), r['value'], mpn, r['lcsc'], r['footprint']])
    print(f'{sum(len(r["refs"]) for _, r in out)} parts, {len(out)} lines -> bom.csv')
    missing = [m for m, r in out if not os.path.isdir(os.path.join(PRJ, '..', '..', 'parts', m.replace('/', '_').replace(' ', '_')))]
    print('MPNs without a folder in the parts library:', missing or 'none')
    fps = {r['footprint'].split(':')[1] for _, r in out}
    nofp = [f for f in fps if not os.path.exists(os.path.join(PRJ, '..', '..', 'kicad', 'GS.pretty', f + '.kicad_mod'))]
    print('footprints missing from kicad/GS.pretty:', nofp or 'none')


if __name__ == '__main__':
    main()
