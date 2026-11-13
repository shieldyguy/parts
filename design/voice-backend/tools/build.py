#!/usr/bin/env python3
"""Regenerates the KiCad project in the parent folder from the sheet scripts here."""
import os, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kisch, gslib, common

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
NAME = 'voice-backend'


def main(only=None):
    proj = kisch.Project(NAME, '2026-11-13', 'A', 'Gentle Suggestions')
    root = proj.sheet('Voice back end', f'{NAME}.kicad_sch', 'Voice back end: SVF and VCA on one LiPo cell')
    mods = [m for m in ('sheet_power', 'sheet_bias', 'sheet_cv', 'sheet_svf', 'sheet_vca') if os.path.exists(os.path.join(os.path.dirname(__file__), m + '.py'))]
    sheets = {m: importlib.import_module(m).draw(proj) for m in mods}
    if os.path.exists(os.path.join(os.path.dirname(__file__), 'sheet_root.py')):
        importlib.import_module('sheet_root').draw(proj, root, sheets)
    else:
        for i, (m, sh) in enumerate(sheets.items()):
            proj.add_subsheet(sh, common.P(20 + 30 * i, 30), common.P(20, 10), [])
    proj.write(OUT)
    used = {}
    for sh in proj.sheets:
        used.update(sh.syms)
    gslib.write_lib(os.path.join(OUT, 'GS.kicad_sym'), [s for s in used.values() if not s.power])
    gslib.write_lib(os.path.join(OUT, 'voice.kicad_sym'), [s for s in used.values() if s.power])
    with open(os.path.join(OUT, 'sym-lib-table'), 'w') as fo:
        fo.write('(sym_lib_table\n  (version 7)\n'
                 '  (lib (name "GS")(type "KiCad")(uri "${KIPRJMOD}/GS.kicad_sym")(options "")(descr "project subset of the parts library, units split per part.json"))\n'
                 '  (lib (name "voice")(type "KiCad")(uri "${KIPRJMOD}/voice.kicad_sym")(options "")(descr "power ports"))\n)\n')
    with open(os.path.join(OUT, 'fp-lib-table'), 'w') as fo:
        fo.write('(fp_lib_table\n  (version 7)\n  (lib (name "GS")(type "KiCad")(uri "${GS_LIB}/GS.pretty")(options "")(descr "parts library footprints"))\n)\n')
    return proj


if __name__ == '__main__':
    main()
