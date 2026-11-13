"""Top level: block diagram, the I/O header, and the notes a builder needs."""
import os
from common import *


def draw(proj, sh, sheets):
    d = Draw(sh)
    sh.paper = 'A3'
    pos = {}
    spec = [
        ('sheet_bias', (40, 14), (22, 12), [('ID_SVF1', 'output', 'R', 3), ('ID_SVF2', 'output', 'R', 6), ('VBL', 'output', 'R', 9)]),
        ('sheet_cv', (40, 32), (22, 12), [('CUTOFF_CV', 'input', 'L', 3), ('VBL', 'input', 'L', 9), ('IABC_F', 'output', 'R', 3)]),
        ('sheet_svf', (76, 14), (24, 30), [('ID_SVF1', 'input', 'L', 3), ('ID_SVF2', 'input', 'L', 6), ('IABC_F', 'input', 'L', 21), ('AUDIO_IN', 'input', 'L', 27),
                                           ('LP', 'output', 'R', 3), ('BP', 'output', 'R', 6), ('LP_OUT', 'output', 'R', 15), ('BP_OUT', 'output', 'R', 18), ('HP_OUT', 'output', 'R', 21)]),
        ('sheet_vca', (120, 14), (22, 18), [('LP', 'input', 'L', 3), ('BP', 'input', 'L', 6), ('VBL', 'input', 'L', 12), ('VCA_CV', 'input', 'L', 15), ('VCA_OUT', 'output', 'R', 3)]),
        ('sheet_power', (40, 52), (22, 8), []),
    ]
    for mod, at, size, pins in spec:
        pos[mod] = proj.add_subsheet(sheets[mod], P(*at), P(*size), [(n, s, side, o * u) for n, s, side, o in pins])
    W = lambda a, b: sh.wire(a, b)
    for n in ('ID_SVF1', 'ID_SVF2'):
        W(pos['sheet_bias'][n], pos['sheet_svf'][n])
    W(pos['sheet_cv']['IABC_F'], pos['sheet_svf']['IABC_F'])
    for n in ('LP', 'BP'):
        W(pos['sheet_svf'][n], pos['sheet_vca'][n])

    def stub(mod, name, dx, label=None):
        x, y = pos[mod][name]
        sh.wire((x, y), (x + dx * u, y))
        sh.label(label or name, (x + dx * u, y), 0 if dx < 0 else 180)
    stub('sheet_bias', 'VBL', 5); stub('sheet_cv', 'VBL', -5); stub('sheet_vca', 'VBL', -5)
    stub('sheet_cv', 'CUTOFF_CV', -9); stub('sheet_svf', 'AUDIO_IN', -8); stub('sheet_vca', 'VCA_CV', -7)
    stub('sheet_vca', 'VCA_OUT', 8); stub('sheet_svf', 'LP_OUT', 7); stub('sheet_svf', 'BP_OUT', 7); stub('sheet_svf', 'HP_OUT', 7)

    # ---- I/O header
    d.block((6, 14), (30, 46), 'I/O header')
    j2 = d.part('61300811121', 'J2', (12, 31), mirror='y', value='1x8  2.54 mm', ref_at=(-4, -12.5, 'l'), val_at=(-4, 12.5, 'l'))
    names = ['GND', 'AUDIO_IN', 'CUTOFF_CV', 'VCA_CV', 'VCA_OUT', 'LP_OUT', 'BP_OUT', 'HP_OUT']
    for k, n in enumerate(names):
        x, y = d.xy(j2, str(k + 1))
        if n == 'GND':
            d.w((j2, '1'), (x + 3, y), (x + 3, y - 2)); d.pwr('GND', (x + 3, y - 2), rot=180)
        else:
            d.w((j2, str(k + 1)), (x + 10, y)); d.lab(n, (x + 10, y), 180)
    d.t('Battery: J1 on the Power sheet.', (7, 44.5))

    notes = open(os.path.join(os.path.dirname(__file__), 'notes_root.txt')).read().split('\n===\n')
    cols = [(6, 66), (60, 66), (112, 66)]
    for (x, y), txt in zip(cols, notes):
        head, body = txt.split('\n', 1)
        d.t(head, (x, y), size=2.0, bold=True)
        sh.text(body, P(x, y + 1.5), 1.27, False, justify='left top')
    d.t('Signal flow: AUDIO_IN -> SVF (LP / BP / HP) -> jumper J3 -> VCA -> VCA_OUT.   Cutoff: pot + CUTOFF_CV -> tempco multiplier -> expo -> both integrators.', (40, 10), size=1.5)
    return sh
