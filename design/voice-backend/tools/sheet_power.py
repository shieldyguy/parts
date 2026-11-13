"""Power: single LiPo cell -> VCC = 2.8 V, linear. No switching converter anywhere."""
from common import *


def draw(proj):
    sh = proj.sheet('Power', 'power.kicad_sch', 'Power: 3.0-4.2 V cell to VCC = 2.8 V, linear', paper='A4')
    d = Draw(sh)
    Y = 24  # cell rail row

    # ---- battery input and reverse-polarity FET
    d.block((6, 10), (30, 54), 'Cell input')
    j1 = d.part('B2B-PH-K-S(LF)(SN)', 'J1', (0, 0), pin_at='1', value='BAT  JST-PH', ref_at=(-9, -6.6, 'l'), val_at=(-9, 6.6, 'l'))
    j1.at = (j1.at[0] + P(13, Y)[0], j1.at[1] + P(13, Y)[1])
    q8 = d.part('AO3401A', 'Q8', (0, 0), rot=90, ref_at=(0, -10.6, 'c'), val_at=(0, -8.4, 'c'))
    q8.at = P(20, Y + 1)          # D at (18, Y), S at (22, Y), G at (20, Y+3)
    d.w((j1, '1'), (q8, FET['d']))
    d.gnd((q8, FET['g']))
    x2, y2 = d.xy(j1, '2')
    d.w((j1, '2'), (x2 + 1.5, y2), (x2 + 1.5, y2 + 2)); d.gnd((x2 + 1.5, y2 + 2))
    d.w((q8, FET['s']), (90, Y))
    d.pwr('VBAT', (24, Y)); d.pwr('PWR_FLAG', (27, Y))
    d.c_gnd('C1', '10u', (27, Y + 1), diel='X5R', pkg='0805', vmin=16); d.w((27, Y), (27, Y + 1))
    d.t('Q8: reverse-battery protection.\nBody diode conducts first, then\nthe channel (VGS = -VBAT).', (7, 52.5))
    d.t('+', (15.2, Y - 0.6), size=1.8, bold=True)

    # ---- 2.5 V reference
    d.block((32, 10), (52, 54), '2.5 V reference')
    r1 = d.R('R1', '430R', (40, Y + 1), 270, pin_at='1'); d.w((40, Y), (r1, '1'))
    yr = Y + 7
    u9 = d.part('CJ431', 'U9', (40, yr), pin_at=REF431['k'], ref_at=(5.5, 9, 'l'), val_at=(5.5, 11.2, 'l'))
    d.w((r1, '2'), (u9, REF431['k']))
    xr, yrr = d.xy(u9, REF431['r']); d.w((u9, REF431['r']), (xr, yr), (40, yr))
    d.gnd((u9, REF431['a']))
    d.c_gnd('C2', '100n', (47, yr + 1)); d.w((40, yr), (47, yr), (47, yr + 1))
    d.lab('REF', (48, yr))
    d.t('1.2 mA at 3.0 V (the CJ431\nneeds 0.45 mA typ, 1 mA max),\n4.0 mA at 4.2 V.', (33, 52.5))

    # ---- error amplifier and pass FET
    d.block((54, 10), (112, 54), 'Error amplifier and pass FET: VCC = 2.5 V x (1 + R2/R3) = 2.80 V')
    r4 = d.R('R4', '10k', (58, yr)); d.w((47, yr), (r4, '1'))
    a = d.part('TLV9002IDDFR', 'U8', (70, yr + 1), unit=2, ref_at=(1.5, 3.4, 'l'), hide_value=True)
    d.w((r4, '2'), (a, OPA[2]['n']))
    xo, yo = d.xy(a, OPA[2]['out'])
    r13 = d.R('R13', '100k', (66.5, yr - 4), lab='ha'); c3 = d.C('C3', '10n', (72, yr - 4), 0, lab='ha')
    d.w((62, yr), (62, yr - 4), (r13, '1')); d.w((r13, '2'), (c3, '1')); d.w((c3, '2'), (xo + 2, yr - 4), (xo + 2, yo), (a, OPA[2]['out']))
    r14 = d.R('R14', '1k', (81, yo)); d.w((xo + 2, yo), (r14, '1'))
    q9 = d.part('AO3401A', 'Q9', (89, yo), mirror='x', ref_at=(4.5, -1, 'l'), val_at=(4.5, 1.2, 'l'))
    d.w((r14, '2'), (q9, FET['g'])); d.lab('GATE', (84, yo))
    xs, ys = d.xy(q9, FET['s']); d.w((q9, FET['s']), (xs, Y))
    xd, yd = d.xy(q9, FET['d']); YV = yd + 2
    d.w((q9, FET['d']), (xd, YV), (109, YV))
    r2 = d.R('R2', '12k', (94, YV + 1), 270, pin_at='1'); d.w((94, YV), (r2, '1'))
    r3 = d.R('R3', '100k', (94, YV + 8), 270, pin_at='1'); d.w((r2, '2'), (r3, '1')); d.gnd((r3, '2'))
    xp, yp = d.xy(a, OPA[2]['p']); YT = YV + 6.5
    d.w((94, YT), (64, YT), (64, yp), (a, OPA[2]['p'])); d.lab('TAP', (80, YT))
    d.c_gnd('C4', '10u', (99, YV + 1), diel='X5R', pkg='0805', vmin=16); d.w((99, YV), (99, YV + 1))
    d.c_gnd('C5', '100n', (104, YV + 1)); d.w((104, YV), (104, YV + 1))
    d.pwr('VCC', (106.5, YV)); d.pwr('PWR_FLAG', (109, YV))
    d.t('U8B integrates the error (R13/C3 over R4): VCC does not move with the cell.\nU8 itself runs from VBAT; its other half is on the Cutoff CV sheet.\nDropout is a few mV, so VCC holds until the cell is at about 2.85 V.', (55, 52.5))

    d.pwr('GND', (20, 70)); d.pwr('PWR_FLAG', (20, 70))
    d.t('Why 2.8 V: it is the highest rail that still regulates at the end of discharge (3.0 V), and the LM13700 runs from 2.2 V.\n'
        'Everything else on the board hangs from VCC, so nothing in the audio path sees the cell voltage.\n'
        'Cell current = load on VCC + (VBAT - 2.5 V) / 430 R:   about 4 mA at 3.0 V and 7 mA at 4.2 V, worst case (20 kHz cutoff, VCA open).', (26, 62))
    return sh
