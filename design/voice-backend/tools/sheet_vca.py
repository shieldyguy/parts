"""VCA: linearized LM13700 half with a diode-starve DIRT control, linear CV to IABC, output amplifier."""
from common import *


def draw(proj):
    sh = proj.sheet('VCA', 'vca.kicad_sch', 'VCA with controllable dirt', paper='A3')
    d = Draw(sh)
    TL, DM = 'TLV9002IDDFR', 'DMMT3906W-7-F'
    YN, YP = 52, 80

    # =================================================================== control: CV -> IABC
    d.block((6, 6), (96, 44), 'Level control: IABC = 0.3 x VCA_CV / 18k  (55 uA at 3.3 V), exactly zero below 10 mV')
    YC = 28
    d.hl('VCA_CV', (10, YC), 'input')
    r70 = d.R('R70', '100k', (16, YC)); d.w((10, YC), (r70, '1')); d.w((r70, '2'), (28, YC))
    d.r_gnd('R71', '43k', (21, YC + 1)); d.w((21, YC), (21, YC + 1))
    d.c_gnd('C40', '3.3n', (25, YC + 1)); d.w((25, YC), (25, YC + 1))
    a = d.part(TL, 'U7', (32, YC + 1), unit=2, mirror='x', ref_at=(1.5, 3.6, 'l'), hide_value=True)
    r72 = d.R('R72', '1k', (40, YC + 1)); d.w((a, OPA[2]['out']), (r72, '1'))
    q7 = d.part('MMBT3904(RANGE:100-300)', 'Q7', (45, YC + 1), value='MMBT3904', ref_at=(3.6, -1, 'l'), val_at=(3.6, 1.2, 'l'))
    d.w((r72, '2'), (q7, BJT['b']))
    xe, ye = d.xy(q7, BJT['e'])
    d.w((q7, BJT['e']), (xe, ye + 2)); d.lab('SE', (xe + 0.5, ye + 2))
    d.r_gnd('R73', '18k', (xe, ye + 3)); d.w((xe, ye + 2), (xe, ye + 3))
    xn, yn = d.xy(a, OPA[2]['n'])
    d.w((a, OPA[2]['n']), (xn - 1, yn), (xn - 1, yn + 6), (xe - 4, yn + 6), (xe - 4, ye + 2), (xe, ye + 2))
    r74 = d.R('R74', '10M', (xe + 6, ye + 2)); d.w((xe, ye + 2), (r74, '1')); d.w((r74, '2'), (xe + 10, ye + 2)); d.pwr('VREF', (xe + 10, ye + 2), rot=270)
    d.t('R74 lifts SE by 3 mV so the VCA\nis fully off at CV = 0 whatever\nU7B\'s offset is.', (xe + 4, ye + 8))
    # PNP mirror
    qa = d.part(DM, 'Q3', (57, 18), rot=180, unit=1, ref_at=(-7, -1, 'l'), hide_value=True)
    qb = d.part(DM, 'Q3', (65, 18), mirror='x', unit=2, ref_at=(3.6, -1, 'l'), val_at=(3.6, 1.2, 'l'))
    d.w((qa, PNP2[1]['b']), (qb, PNP2[2]['b']))
    xca, yca = d.xy(qa, PNP2[1]['c']); xcq, ycq = d.xy(q7, BJT['c'])
    d.w((q7, BJT['c']), (xcq, yca + 2), (xca, yca + 2), (qa, PNP2[1]['c'])); d.w((61, 18), (61, yca + 2), (xca, yca + 2))
    for q, pm, ref in ((qa, PNP2[1], 'R75'), (qb, PNP2[2], 'R76')):
        x, y = d.xy(q, pm['e'])
        r = d.R(ref, '1k', (x, y - 5), 270, pin_at='1', lab='vl' if ref == 'R75' else 'v'); d.pwr('VCC', (r, '1')); d.w((r, '2'), (q, pm['e']))
    d.t('1:1 mirror', (59, 25.5))

    # =================================================================== audio path
    d.block((6, 48), (160, 108), 'Audio path: gain = IABC / (ID + 9 uA) x R86 / R81')
    m = d.part('LM13700MX/NOPB', 'U2', (72, 66), unit=1, ref_at=(-2, -9.5, 'l'), hide_value=True)
    o = OTA[1]
    xn_, yn_ = d.xy(m, o['n']); xp_, yp_ = d.xy(m, o['p']); xd, yd = d.xy(m, o['db']); xo, yo = d.xy(m, o['out']); xa, ya = d.xy(m, o['abc'])
    XR = 65
    d.w((m, o['n']), (XR, yn_), (XR, YN)); d.w((m, o['p']), (XR, yp_), (XR, YP))
    xcb, ycb = d.xy(qb, PNP2[2]['c'])
    d.w((qb, PNP2[2]['c']), (xcb, ycb + 6), (xa, ycb + 6), (m, o['abc'])); d.lab('IABC_V', (xa, 42), rot=90)
    # input select, coupling, input resistor (IN+ row)
    j3 = d.part('PZ254V-11-03P', 'J3', (14, YP - 8), rot=90, value='SOURCE', ref_at=(0, -5.8, 'c'), val_at=(0, -3.6, 'c'))
    x1, y1 = d.xy(j3, '1'); x2, y2 = d.xy(j3, '2'); x3, y3 = d.xy(j3, '3')
    d.w((j3, '1'), (x1, y1 + 1.5), (x1 - 3, y1 + 1.5)); d.hl('LP', (x1 - 3, y1 + 1.5), 'input')
    d.w((j3, '3'), (x3, y3 + 1.5), (x3 + 3, y3 + 1.5)); d.hl('BP', (x3 + 3, y3 + 1.5), 'input', rot=0)
    c41 = d.C('C41', '2.2u', (22, YP), 0, diel='X5R', vmin=16)
    d.w((j3, '2'), (x2, YP), (c41, '1')); d.lab('VCA_IN', (15, YP))
    r81 = d.R('R81', '12k', (32, YP)); d.w((c41, '2'), (r81, '1')); d.w((r81, '2'), (XR, YP))
    d.t('jumper: LP or BP', (8, YP + 3))
    # balance arm on IN- row
    r82 = d.R('R82', '12k', (32, YN)); c42 = d.C('C42', '2.2u', (22, YN), 0, diel='X5R', vmin=16)
    d.w((XR, YN), (r82, '2')); d.w((r82, '1'), (c42, '2')); d.w((c42, '1'), (16, YN), (16, YN + 2)); d.gnd((16, YN + 2))
    d.t('same impedance as the input arm, AC only', (18, YN + 4.5))
    # Rb to a VREF-level node (not to ground): the input nodes then stay inside the OTA's window when DIRT starves the diodes
    r83 = d.R('R83', '5.6k', (48, YN + 1), 270, pin_at='1'); d.w((48, YN), (r83, '1'))
    x83, y83 = d.xy(r83, '2'); d.w((r83, '2'), (x83 + 3, y83)); d.lab('VRB', (x83 + 3, y83))
    r84 = d.R('R84', '3.6k', (48, YP + 1), 270, pin_at='1'); d.w((48, YP), (r84, '1'))
    rv8 = trimmer_rheostat(d, 'RV8', d.xy(r84, '2'), '10k  VCA NULL', gnd=False)
    x1, y1 = d.xy(rv8, '1'); x3, y3 = d.xy(rv8, '3')
    r91 = d.R('R91', '3.3k', (x1 - 5, y1), 270, pin_at='1', lab='vl'); d.w((x1, y1), (r91, '1')); d.w((r91, '2'), (x1 - 5, y3 + 1), (x3, y3 + 1), (rv8, '3'))
    d.w((x3, y3 + 1), (x3 + 3, y3 + 1)); d.lab('VRB', (x3 + 3, y3 + 1))
    # local return for the Rb pair: keeps the VCA's signal current out of VREF
    r92 = d.R('R92', '100R', (30, 100)); d.pwr('VREF', (25, 100), rot=90); d.w((25, 100), (r92, '1')); d.w((r92, '2'), (38, 100)); d.lab('VRB', (38, 100))
    d.c_gnd('C48', '10u', (35, 101), diel='X5R', pkg='0805', vmin=16); d.w((35, 100), (35, 101))
    d.t('Rb return, decoupled from VREF', (22, 97.5))
    d.t('Rb = 5.6k each side also sets\nthe dirt ceiling (b = 2 VT / Rb)', (32, 66))
    # diode-bias source with DIRT control
    q5 = d.part('MMBT3906', 'Q5', (xd - 6, yd - 2), mirror='x', ref_at=(3.6, -1, 'l'), val_at=(3.6, 1.2, 'l'))
    d.w((q5, BJT['c']), (xd - 5, yd), (m, o['db']))
    x5, y5 = d.xy(q5, BJT['e'])
    r87 = d.R('R87', '1.2k', (x5, y5 - 5), 270, pin_at='1'); d.pwr('VCC', (r87, '1')); d.w((r87, '2'), (q5, BJT['e']))
    xb5, yb5 = d.xy(q5, BJT['b']); d.w((q5, BJT['b']), (xb5 - 2, yb5)); d.lab('IDB', (xb5 - 2, yb5), 180)

    # =================================================================== DIRT pot
    d.block((100, 6), (160, 44), 'DIRT: slides the base of Q5 from VBL (80 uA, clean) toward VCC (a few uA)')
    d.pwr('VCC', (112, 14))
    r88 = d.R('R88', '22k', (112, 14), 270, pin_at='1', lab='vl')
    rv9 = d.part('RK09L1140A2U', 'RV9', (112, 19), rot=270, pin_at='3', value='10k lin  DIRT', ref_at=(5, 7.4, 'l'), val_at=(5, 9.6, 'l'))
    d.w((r88, '2'), (rv9, '3'))
    xv, yv = d.xy(rv9, '1'); d.w((rv9, '1'), (xv, yv + 4)); d.hl('VBL', (xv, yv + 4), 'input', rot=270)
    x4, y4 = d.xy(rv9, '4'); d.w((rv9, '4'), (x4 - 2, y4), (x4 - 2, y4 + 2)); d.gnd((x4 - 2, y4 + 2))
    xw, yw = d.xy(rv9, '2'); d.w((rv9, '2'), (xw + 4, yw)); d.lab('IDB', (xw + 4, yw))
    d.t('CW = dirtier. Fully CCW the VCA is at its cleanest\n(under 0.1 % THD at 0.35 V p-p in). Turning up starves the\nlinearizing diodes: the gain rises up to 15 dB and the\ntransfer bends into a tanh; the output can never exceed\nIABC x R86, so the level CV still bounds the loudness.', (124, 30))

    # =================================================================== output amplifier
    t = d.part(TL, 'U7', (xo + 14, yo + 1), unit=1, ref_at=(1.5, -5.6, 'l'), val_at=(1.5, 5.6, 'l'))
    d.w((m, o['out']), (t, OPA[1]['n']))
    d.pwr('VCC', (t, '8')); d.gnd((t, '4'))
    xt, yt = d.xy(t, OPA[1]['p']); d.w((t, OPA[1]['p']), (xt - 1.5, yt)); d.pwr('VREF', (xt - 1.5, yt), rot=90)
    xto, yto = d.xy(t, OPA[1]['out']); xA = xo + 4; xB = xto + 2
    r86 = d.R('R86', '22k', (xo + 14, yo - 9), lab='ha'); d.w((xA, yo), (xA, yo - 9), (r86, '1')); d.w((r86, '2'), (xB, yo - 9), (xB, yto), (t, OPA[1]['out']))
    c43 = d.C('C43', '100p', (xo + 14, yo - 15), 0, diel='C0G', lab='ha'); d.w((xA, yo - 9), (xA, yo - 15), (c43, '1')); d.w((c43, '2'), (xB, yo - 15), (xB, yo - 9))
    c44 = d.C('C44', '2.2u', (xB + 6, yto), 0, diel='X5R', vmin=16); d.w((xB, yto), (c44, '1'))
    r89 = d.R('R89', '100R', (xB + 16, yto)); d.w((c44, '2'), (r89, '1'))
    d.r_gnd('R90', '100k', (xB + 10, yto + 1)); d.w((xB + 10, yto), (xB + 10, yto + 1))
    d.w((r89, '2'), (xB + 22, yto)); d.hl('VCA_OUT', (xB + 22, yto), 'output', rot=0)
    d.lab('VCA_DC', (xB + 0.5, yto))

    # =================================================================== U2 supply etc.
    pw = d.part('LM13700MX/NOPB', 'U2', (128, 92), unit=5, ref_at=(3.5, -1.2, 'l'), val_at=(3.5, 1.2, 'l'))
    d.pwr('VCC', (pw, '11')); d.gnd((pw, '6'))
    for un, x in ((3, 144), (4, 152)):
        bu = d.part('LM13700MX/NOPB', 'U2', (x, 96), unit=un, ref_at=(-4, -6.5, 'l'), hide_value=True)
        for pn in bu.pins():
            d.nc((bu, pn))
    decouple(d, 'C45', (142, 82)); d.t('U2', (144.5, 84.5))
    decouple(d, 'C47', (112, 90)); d.t('U7', (114.5, 92.5))
    d.t('U2B is the multiplier on the Cutoff CV sheet.', (124, 104))

    d.t('RV8 (VCA NULL): with no audio, switch VCA_CV between 0 and 3.3 V and trim until VCA_DC does not move (under 1 mV): that nulls the control feedthrough.\n'
        'Distortion is a separate matter: the 2nd harmonic is set by how well U2A\'s diodes match its input pair (HD2 = 0.14 % per mV at this level) and no external trim\n'
        'reaches it. The input level is therefore kept at about 15 mV p-p across the OTA inputs, a quarter of the 60 mV p-p the data sheet allows for 0.1 %.', (6, 113))
    return sh
