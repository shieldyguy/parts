"""Cutoff control: CV summing, temperature-compensating multiplier, exponential converter."""
from common import *


def draw(proj):
    sh = proj.sheet('Cutoff CV', 'cutoff_cv.kicad_sch', 'Cutoff control: CV sum, tempco multiplier, exponential converter', paper='A3')
    d = Draw(sh)
    TL, DM = 'TLV9002IDDFR', 'DMMT3906W-7-F'

    # =================================================================== CV summing
    d.block((6, 59), (62, 104), 'CV summing: 1.8 uA per octave into MP')
    BX = 46                      # summing bus
    # cutoff pot between two 22k: 0.93 V span, 93 uA
    d.pwr('VCC', (14, 66))
    r20 = d.R('R20', '22k', (14, 66), 270, pin_at='1', lab='vl')
    rv1 = d.part('RK09L1140A2U', 'RV1', (14, 70), rot=270, pin_at='3', value='10k lin  CUTOFF', ref_at=(5, 7.4, 'l'), val_at=(5, 9.6, 'l'))
    d.w((r20, '2'), (rv1, '3'))
    r21 = d.R('R21', '22k', (14, 74), 270, pin_at='1', lab='vl'); d.w((rv1, '1'), (r21, '1')); d.gnd((r21, '2'))
    d.w((rv1, '4'), (10, 70), (10, 72)); d.gnd((10, 72))
    r22 = d.R('R22', '13k', (38, 72)); d.w((rv1, '2'), (r22, '1')); d.w((r22, '2'), (BX, 72))
    d.t('CW = higher', (24, 71.3))
    # external CV
    d.hl('CUTOFF_CV', (10, 82), 'input')
    r23 = d.R('R23', '180k', (38, 82)); d.w((10, 82), (r23, '1')); d.w((r23, '2'), (BX, 82))
    d.r_gnd('R24', '10k', (20, 83)); d.w((20, 82), (20, 83))
    d.t('0 to 3.3 V, 0.33 V/oct', (22, 81.3))
    # offset that makes CV = 0 V mean "no shift"
    d.pwr('VCC', (30, 88), rot=90)
    r25 = d.R('R25', '180k', (38, 88)); d.w((30, 88), (r25, '1')); d.w((r25, '2'), (BX, 88))
    # tune
    rv3 = d.part('3362P-1-504', 'RV3', (22, 96), rot=270, value='500k  TUNE', ref_at=(-3.5, -1.2, 'r'), val_at=(-3.5, 1.2, 'r'))
    d.pwr('VCC', (rv3, '1')); d.gnd((rv3, '3'))
    r26 = d.R('R26', '1M', (38, 96)); d.w((rv3, '2'), (r26, '1')); d.w((r26, '2'), (BX, 96))
    d.w((BX, 72), (BX, 96))
    d.lab('CVSUM', (BX, 84), rot=90)
    d.t('about +-0.75 oct', (25, 99.5))

    # =================================================================== multiplier
    d.block((6, 8), (100, 56), 'Temperature-compensating multiplier: gain = IABC / ID, with ID set by a fraction of one VBE (falls 0.33 %/K, like 1/T)')
    m = d.part('LM13700MX/NOPB', 'U2', (72, 36), unit=2, ref_at=(-2, -9.5, 'l'), hide_value=True)
    o = OTA[2]
    xn, yn = d.xy(m, o['n']); xp, yp = d.xy(m, o['p']); xd, yd = d.xy(m, o['db']); xo, yo = d.xy(m, o['out']); xa, ya = d.xy(m, o['abc'])
    XR = 65                       # riser
    YN, YP = 24, 46               # MN row, MP row
    d.w((m, o['n']), (XR, yn), (XR, YN)); d.w((m, o['p']), (XR, yp), (XR, YP))
    d.lab('MN', (XR - 2.5, YN)); d.lab('MP', (XR - 2.5, YP))
    # MP: Rb_p + trimmer, and the CV sum through the calibration jumper
    r27 = d.R('R27', '75k', (58, YP + 1), 270, pin_at='1'); d.w((XR, YP), (52, YP)); d.w((58, YP), (r27, '1'))
    rv4 = trimmer_rheostat(d, 'RV4', d.xy(r27, '2'), '10k  COMP NULL')
    jp1 = d.part('PZ254V-11-02P', 'JP1', (50, YP - 2), rot=90, value='CAL', ref_at=(0, -4.6, 'c'), val_at=(0, -2.4, 'c'))
    d.w((jp1, '2'), (52, YP)); d.w((jp1, '1'), (BX, YP), (BX, 72))
    # MN: Rb_n, balance resistor through the second calibration jumper
    d.w((XR, YN), (56, YN))
    d.r_gnd('R28', '82k', (60, YN + 1)); d.w((60, YN), (60, YN + 1))
    jp2 = d.part('PZ254V-11-02P', 'JP2', (54, YN - 2), rot=90, value='CAL', ref_at=(0, -4.6, 'c'), val_at=(0, -2.4, 'c'))
    d.w((jp2, '2'), (56, YN))
    d.w((jp2, '1'), (47, YN))
    r29 = d.R('R29', '41.2k', (47, YN - 5), 270, pin_at='1', lab='vl'); d.pwr('VCC', (r29, '1')); d.w((r29, '2'), (47, YN))
    d.r_gnd('R39', '41.2k', (47, YN + 1), lab='vl'); d.w((47, YN), (47, YN + 1))
    d.t('R29 || R39 = 20.6k at VCC/2: the same impedance as all the CVSUM resistors\nin parallel, so the node voltage cancels. Everything here is ratiometric to VCC.', (8, 14))
    # ID source: a third of VBE(Q4A) plus a constant, across R30. A whole VBE does not fit under a 2.8 V rail.
    d.w((m, o['db']), (37, yd))
    qo = d.part(DM, 'Q4', (36, yd - 2), mirror='x', unit=2, ref_at=(3.6, -1, 'l'), val_at=(3.6, 1.2, 'l'))   # collector on the DB row
    xe, ye = d.xy(qo, PNP2[2]['e'])
    r30 = d.R('R30', '5.1k', (xe, ye - 5), 270, pin_at='1'); d.pwr('VCC', (r30, '1')); d.w((r30, '2'), (qo, PNP2[2]['e']))
    sv = d.part(TL, 'U8', (27, yd - 2), unit=1, ref_at=(1.5, 5.6, 'l'), val_at=(1.5, 7.8, 'l'))
    d.pwr('VBAT', (sv, '8')); d.gnd((sv, '4'))
    d.w((sv, OPA[1]['out']), (qo, PNP2[2]['b']))
    xsn, ysn = d.xy(sv, OPA[1]['n']); xsp, ysp = d.xy(sv, OPA[1]['p'])
    d.w((xe, ye - 0.5), (33, ye - 0.5), (33, yd - 10.5), (21, yd - 10.5), (21, ysn), (sv, OPA[1]['n']))
    # reference: Q4A as a diode from VCC, divider across it, R17 to ground adds the constant part
    XD = 16
    d.w((sv, OPA[1]['p']), (XD, ysp)); d.lab('HALF', (17, ysp))
    ra = d.R('R15', '510k', (XD, ysp - 5), 270, pin_at='1', lab='vl'); d.pwr('VCC', (ra, '1')); d.w((ra, '2'), (XD, ysp))
    rb = d.R('R16', '1M', (XD, ysp + 1), 270, pin_at='1', lab='vl'); d.w((XD, ysp), (rb, '1'))
    d.r_gnd('R17', '10M', (20, ysp + 1)); d.w((20, ysp), (20, ysp + 1))
    xv, yvd = d.xy(rb, '2')
    qs = d.part(DM, 'Q4', (10, yvd - 2), rot=180, unit=1, ref_at=(-7, -1, 'l'), hide_value=True)
    d.pwr('VCC', (qs, PNP2[1]['e']))
    xcs, ycs = d.xy(qs, PNP2[1]['c']); xbs, ybs = d.xy(qs, PNP2[1]['b'])
    d.w((qs, PNP2[1]['b']), (xbs + 1.5, ybs), (xbs + 1.5, ycs), (qs, PNP2[1]['c'])); d.w((xbs + 1.5, ycs), (XD, ycs)); d.lab('VD', (xbs + 2, ycs))
    d.r_gnd('R31', '300k', (xcs, ycs + 1), lab='vl'); d.w((qs, PNP2[1]['c']), (xcs, ycs + 1))
    d.lab('IDM', (44, yd))
    d.t('Q4A is a diode from VCC at 7 uA: VBE = 0.56 V, falling 2 mV/K.\nR15/R16/R17 put VBE/3 + 90 mV across R30 (U8A): 280 mV,\nfalling 0.33 %/K. R17 sets how much of it is constant.', (21, 49.5))
    # IABC source: constant, copied from the bias sheet
    q6 = d.part('MMBT3906', 'Q6', (xa - 1, ya - 9.5), mirror='x', ref_at=(3.6, -1, 'l'), val_at=(3.6, 1.2, 'l'))
    d.w((q6, BJT['c']), (m, o['abc']))
    r32 = d.R('R32', '15k', (xa, ya - 16.5), 270, pin_at='1'); d.pwr('VCC', (r32, '1')); d.w((r32, '2'), (q6, BJT['e']))
    xb6, yb6 = d.xy(q6, BJT['b']); d.hl('VBL', (xb6 - 4, yb6), 'input'); d.w((xb6 - 4, yb6), (q6, BJT['b']))
    d.t('12 uA', (xa + 0.6, ya - 3))

    # =================================================================== TIA
    t = d.part(TL, 'U6', (xo + 16, yo + 1), unit=2, ref_at=(1.5, 3.4, 'l'), hide_value=True)
    d.w((m, o['out']), (t, OPA[2]['n']))
    xt, yt = d.xy(t, OPA[2]['p']); d.w((t, OPA[2]['p']), (xt - 1.5, yt)); d.pwr('VREF', (xt - 1.5, yt), rot=90)
    xto, yto = d.xy(t, OPA[2]['out'])
    xA = xo + 5; YF = yo - 7; xB = xto + 2
    r33 = d.R('R33', '47k', (xA + 4, YF)); d.w((xA, yo), (xA, YF), (r33, '1'))
    rv2 = d.part('3314J-1-103E', 'RV2', (0, 0), rot=90, value='10k  SCALE', ref_at=(0, 3.6, 'c'), val_at=(0, 5.8, 'c'))
    rv2.at = (P(xA + 10, YF)[0], P(xA + 10, YF)[1] + 1.27)
    d.w((r33, '2'), (rv2, '1'))
    xw, yw = d.xy(rv2, '2'); x3, y3 = d.xy(rv2, '3')
    d.w((rv2, '2'), (x3, yw), (rv2, '3')); d.w((rv2, '3'), (xB, YF), (xB, yto), (t, OPA[2]['out']))
    r34 = d.R('R34', '10k', (xA + 10, YF - 4), lab='ha'); x1, y1 = d.xy(rv2, '1')
    d.w((x1, y1), (x1, YF - 4), (r34, '1')); d.w((r34, '2'), (x3, YF - 4), (x3, y3))
    c20 = d.C('C20', '10n', (xA + 8, YF - 10), 0, lab='ha'); d.w((xA, YF), (xA, YF - 10), (c20, '1')); d.w((c20, '2'), (xB, YF - 10), (xB, YF))
    d.t('18.0 mV per octave at VB (27 C)', (xA + 1, YF + 6.2))

    # =================================================================== exponential converter
    d.block((104, 8), (158, 68), 'Exponential converter (matched pair Q1)')
    xq = 118; yq = yto + 9
    q1b = d.part(DM, 'Q1', (xq, yq), mirror='x', unit=2, ref_at=(-6.5, 3.2, 'l'), hide_value=True)
    q1a = d.part(DM, 'Q1', (xq + 10, yq), rot=180, unit=1, ref_at=(1.5, 3.2, 'l'), val_at=(-12.7, 9, 'c'))
    d.w((xB, yto), (xq - 4, yto), (xq - 4, yq), (q1b, PNP2[2]['b'])); d.lab('VB', (xB + 2, yto))
    xe1, ye1 = d.xy(q1b, PNP2[2]['e']); xe2, ye2 = d.xy(q1a, PNP2[1]['e'])
    d.w((q1b, PNP2[2]['e']), (xe1, ye1 - 1), (xe2, ye1 - 1), (q1a, PNP2[1]['e']))
    xm = (xe1 + xe2) / 2
    r35 = d.R('R35', '2.2k', (xm, ye1 - 6), 270, pin_at='1', lab='vl'); d.w((r35, '2'), (xm, ye1 - 1))
    xbA, ybA = d.xy(q1a, PNP2[1]['b']); d.w((q1a, PNP2[1]['b']), (xbA + 2, ybA)); d.pwr('VREF', (xbA + 2, ybA), rot=270)
    # servo, drawn facing left so its output lands on R35
    s = d.part(TL, 'U6', (xm + 16, ye1 - 9), mirror='y', unit=1, ref_at=(-2.5, -6.5, 'r'), val_at=(-2.5, 7.5, 'r'))
    xso, yso = d.xy(s, OPA[1]['out'])
    d.w((s, OPA[1]['out']), (xm, yso), (r35, '1'))
    d.pwr('VCC', (s, '8')); d.gnd((s, '4'))
    xsn, ysn = d.xy(s, OPA[1]['n']); xsp, ysp = d.xy(s, OPA[1]['p'])
    xc1, yc1 = d.xy(q1a, PNP2[1]['c'])
    XX = xsn + 4
    d.w((q1a, PNP2[1]['c']), (xc1, yc1 + 2), (XX, yc1 + 2), (XX, ysn), (s, OPA[1]['n'])); d.lab('X', (xc1 + 2, yc1 + 2))
    d.r_gnd('R36', '100k', (xc1, yc1 + 3)); d.w((xc1, yc1 + 2), (xc1, yc1 + 3))
    c21 = d.C('C21', '1n', (xm + 14, yso - 10), 0, lab='ha'); d.w((xm + 4, yso), (xm + 4, yso - 10), (c21, '1')); d.w((c21, '2'), (XX, yso - 10), (XX, ysn))
    # VX reference
    xv = XX + 6
    d.w((s, OPA[1]['p']), (xv, ysp))
    r37 = d.R('R37', '220k', (xv, ysp - 5), 270, pin_at='1'); d.pwr('VCC', (r37, '1')); d.w((r37, '2'), (xv, ysp))
    d.r_gnd('R38', '47k', (xv, ysp + 1)); d.w((xv, ysp), (xv, ysp + 1))
    d.c_gnd('C22', '100n', (xv + 5, ysp + 1)); d.w((xv, ysp), (xv + 5, ysp), (xv + 5, ysp + 1))
    d.lab('VX', (xv + 0.5, ysp))
    xc2, yc2 = d.xy(q1b, PNP2[2]['c'])
    d.w((q1b, PNP2[2]['c']), (xc2, yc2 + 10)); d.hl('IABC_F', (xc2, yc2 + 10), 'output', rot=270)
    d.t('IREF = VX / R36 = 4.9 uA (pivot, ~630 Hz)', (xc1 + 6, yc1 + 6))
    d.t('to both integrator\nbias pins: 0.1 to\n100 uA total', (xc2 - 11, yc2 + 6))
    d.t('R35 limits the total to 0.25 mA\n(LM13700 IABC abs max 2 mA).', (106, 64))

    # =================================================================== test header, decoupling, notes
    d.block((104, 72), (158, 94), 'Test points')
    j4 = d.part('PZ254V-11-04P', 'J4', (124, 84), mirror='y', value='TEST', ref_at=(2, -7, 'l'), val_at=(2, 7, 'l'))
    for pin, kind, name in (('1', 'pwr', 'GND'), ('2', 'pwr', 'VREF'), ('3', 'lab', 'VB'), ('4', 'pwr', 'VCC')):
        x, y = d.xy(j4, pin)
        d.w((j4, pin), (x + 4, y))
        if kind == 'lab':
            d.lab(name, (x + 4, y))
        else:
            d.pwr(name, (x + 4, y), rot=270 if name != 'GND' else 90)
    d.t('VB - VREF is the expo drive:\n0 mV at the pivot, -18 mV per octave up.', (136, 88))
    decouple(d, 'C23', (150, 79)); d.t('U6', (152.5, 81.5))

    decouple(d, 'C6', (142, 79), rail='VBAT'); d.t('U8', (144.5, 81.5))
    d.t('How the compensation works\n'
        'f = IABC / (2 pi C ID Rin), and IABC = IREF exp(-(VB - VREF) / VT): the exponent needs a drive that grows with absolute temperature.\n'
        'U2B is a translinear multiplier: its output is IABC(Q6) x (CV current) / ID. Q6 is constant; ID is a VBE-derived voltage across R30, which falls\n'
        '0.33 %/K - to first order the same as 1/T. So the drive at VB rises 0.33 %/K and cancels kT/q. No tempco resistor or thermistor.\n'
        'It is exact at one temperature (set by R31) and second order either side: VBE/R and 1/T curve in opposite directions.\n'
        'RV4 nulls the multiplier offset so the pivot itself does not drift; JP1/JP2 open the CV inputs for that adjustment.', (64, 111))
    return sh
