"""Power: single LiPo cell -> 5.65 V boost -> +5 V LDO -> -5 V charge pump."""
from common import *


def draw(proj):
    sh = proj.sheet('Power', 'power.kicad_sch', 'Power: 3.0-4.2 V cell to +5 V / -5 V', paper='A4')
    d = Draw(sh)
    Y = 20  # main rail row

    # ---- battery input and reverse-polarity FET
    d.block((6, 10), (30, 38), 'Cell input')
    j1 = d.part('B2B-PH-K-S(LF)(SN)', 'J1', (0, 0), pin_at='1', value='BAT  JST-PH', ref_at=(-9, -6.6, 'l'), val_at=(-9, 6.6, 'l'))
    j1.at = (j1.at[0] + P(13, Y)[0], j1.at[1] + P(13, Y)[1])
    q8 = d.part('AO3401A', 'Q8', (0, 0), rot=90, ref_at=(0, -10.6, 'c'), val_at=(0, -8.4, 'c'))
    q8.at = P(20, Y + 1)          # D at (18, Y), S at (22, Y), G at (20, Y+3)
    d.w((j1, '1'), (q8, '3'))
    d.gnd((q8, '1'))
    x2, y2 = d.xy(j1, '2')
    d.w((j1, '2'), (x2 + 1.5, y2), (x2 + 1.5, y2 + 2)); d.gnd((x2 + 1.5, y2 + 2))
    d.w((q8, '2'), (40, Y))
    d.pwr('VBAT', (24, Y)); d.pwr('PWR_FLAG', (27, Y))
    d.c_gnd('C1', '10u', (27, Y + 1), diel='X5R', pkg='0805', vmin=16); d.w((27, Y), (27, Y + 1))
    d.t('Q8: reverse-battery protection.\nBody diode conducts first, then\nthe channel (VGS = -VBAT).', (7, 36.5))
    d.t('+', (15.2, Y - 0.6), size=1.8, bold=True)

    # ---- boost converter
    d.block((32, 10), (72, 38), 'Boost to 5.65 V (PFM)')
    d.w((40, Y), (46, Y))
    l1 = d.D('FNR3015S100MT', 'L1', (48, Y), value='10uH  0.9 A sat')
    d.w((46, Y), (l1, '1'))
    u8 = d.part('TPS61040DBVR', 'U8', (44, Y + 6), mirror='y', ref_at=(-8.9, 7.4, 'l'), val_at=(-8.9, 9.4, 'l'))
    # mirrored: VIN, EN on the left; SW, GND, FB on the right
    d.w((u8, '5'), (39, Y + 5), (39, Y)); d.w((u8, '4'), (39, Y + 7), (39, Y + 5))
    d.c_gnd('C2', '10u', (35, Y + 1), diel='X5R', pkg='0805', vmin=16); d.w((35, Y), (35, Y + 1))
    d.w((l1, '2'), (52, Y)); d.w((u8, '1'), (51, Y + 5), (51, Y))
    d.lab('SW', (49, Y + 5))
    d1 = d.D('B5819WS', 'D1', (54, Y)); d.w((52, Y), (d1, '1'))
    d.w((u8, '2'), (49, Y + 6), (49, Y + 10)); d.gnd((49, Y + 10))
    d.w((d1, '2'), (68, Y))
    r1 = d.R('R1', '430k', (58, Y + 1), 270, pin_at='1'); d.w((58, Y), (58, Y + 1))
    c3 = d.C('C3', '22p', (62, Y + 1), 270, diel='C0G', pin_at='1'); d.w((62, Y), (62, Y + 1))
    yf = Y + 7
    d.w((r1, '2'), (58, yf)); d.w((c3, '2'), (62, yf), (58, yf)); d.w((u8, '3'), (58, yf))
    d.lab('FB', (53, yf))
    d.r_gnd('R2', '120k', (58, yf + 1)); d.w((58, yf), (58, yf + 1))
    d.c_gnd('C4', '10u', (67, Y + 1), diel='X5R', pkg='0805', vmin=16); d.w((67, Y), (67, Y + 1))
    d.lab('VBOOST', (63, Y))
    d.t('VBOOST = 1.233 V x (1 + R1/R2) = 5.65 V\nEN tied high: runs whenever the cell is connected.', (33, 36.5))

    # ---- ripple filter and LDO
    d.block((74, 10), (112, 38), 'Ripple filter and +5 V LDO')
    d.w((68, Y), (76, Y))
    r3 = d.R('R3', '33R', (78, Y)); d.w((76, Y), (r3, '1'))
    d.w((r3, '2'), (86, Y)); d.lab('VPRE', (81, Y))
    d.c_gnd('C5', '22u', (84, Y + 1), diel='X5R', pkg='0805', vmin=16); d.w((84, Y), (84, Y + 1))
    u9 = d.part('HT7550-1', 'U9', (90, Y), ref_at=(-5, -9, 'l'), val_at=(-5, 8.6, 'l'))
    d.w((u9, '1'), (95, Y + 2), (95, Y + 6)); d.gnd((95, Y + 6))
    d.w((u9, '3'), (95, Y - 2), (108, Y - 2))
    d.c_gnd('C6', '10u', (99, Y - 1), diel='X5R', pkg='0805', vmin=16); d.w((99, Y - 2), (99, Y - 1))
    d.c_gnd('C7', '100n', (103.5, Y - 1)); d.w((103.5, Y - 2), (103.5, Y - 1))
    d.pwr('+5V', (107, Y - 2)); d.pwr('PWR_FLAG', (110, Y - 2)); d.w((108, Y - 2), (110, Y - 2))
    d.t('R3/C5 (220 Hz) plus the LDO keep the boost\nconverter\'s load-dependent pulse ripple off +5V.\nHeadroom: 5.65 V - 33R x 4 mA = 5.5 V in.', (75, 36.5))

    # ---- charge-pump inverter
    Y2 = 52
    d.block((6, 42), (60, 68), '-5 V charge pump (V- for the LM13700s only)')
    d.pwr('+5V', (12, Y2 - 2))
    r4 = d.R('R4', '10R', (15, Y2 - 2)); d.w((12, Y2 - 2), (r4, '1'))
    u10 = d.part('ICL7660AIBAZA-T', 'U10', (30, Y2 + 4), mirror='y', ref_at=(-12.7, -9, 'l'), val_at=(-12.7, -7, 'l'))
    # mirrored: V+, OSC, LV, VOUT on the left; NC, CAP+, GND, CAP- on the right
    xv, yv = d.xy(u10, '8')
    d.w((r4, '2'), (20, Y2 - 2), (20, yv), (u10, '8'))
    d.c_gnd('C8', '10u', (20, yv + 5), diel='X5R', pkg='0805', vmin=16) if False else None
    c8 = d.C('C8', '10u', (18.5, Y2 - 1), 270, diel='X5R', pkg='0805', vmin=16, pin_at='1', lab='vl'); d.w((18.5, Y2 - 2), (18.5, Y2 - 1)); d.gnd((c8, '2'))
    d.nc((u10, '7')); d.nc((u10, '6')); d.nc((u10, '1'))
    xo, yo = d.xy(u10, '5')
    d.w((u10, '5'), (22, yo), (22, yo + 4), (44, yo + 4))
    xc, yc = d.xy(u10, '2'); xm, ym = d.xy(u10, '4')
    c9 = d.C('C9', '10u', (40, yc), 270, diel='X5R', pkg='0805', vmin=16, pin_at='1')
    d.w((u10, '2'), (c9, '1')); d.w((u10, '4'), (38, ym), (38, ym + 1.5), (40, ym + 1.5), (c9, '2'))
    xg, yg = d.xy(u10, '3'); d.w((u10, '3'), (xg + 1.5, yg)); d.pwr('GND', (xg + 1.5, yg), rot=90)
    yn = yo + 4
    c10 = d.C('C10', '22u', (48, yn - 5), 270, diel='X5R', pkg='0805', vmin=16, pin_at='1')
    d.pwr('GND', (48, yn - 5), rot=180); d.w((c10, '2'), (48, yn)); d.w((44, yn), (56, yn))
    d.pwr('-5V', (52, yn)); d.pwr('PWR_FLAG', (56, yn), rot=180)
    d.lab('V7660', (20, Y2 + 0.5), rot=90)
    d.t('LV open (V+ > 3.5 V). OSC open: ~10 kHz pump.\nR4/C8 keep the pump\'s input pulses off +5V.\nLoad is under 1 mA, so -5V sits near -4.9 V.', (7, 66.5))
    d.pwr('GND', (66, 62)); d.pwr('PWR_FLAG', (66, 62), rot=0)

    d.t('Budget on the +5 V rail, worst case (cutoff 20 kHz, VCA fully open):  3.5 mA.\n'
        'Cell current = I(+5V) x 5.65 V / VBAT / efficiency (~0.8):   8.2 mA at 3.0 V,   5.9 mA at 4.2 V.\n'
        'Typical playing (cutoff ~1 kHz): about 2.4 mA on +5 V, 5.6 mA from a 3.0 V cell.\n'
        'Everything downstream runs from the regulated +5 V / -5 V, so performance does not move with cell voltage.', (64, 52))
    return sh
