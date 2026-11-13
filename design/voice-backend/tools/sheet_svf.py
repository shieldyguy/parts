"""State-variable filter: two linearized LM13700 integrators, soft amplitude limiter, HP summer."""
from common import *


def integrator(d, ref_unit, centre, YN, YP, XR):
    """Place one OTA half; bring IN- up to row YN and IN+ down to row YP at riser XR. Returns the part and pin map."""
    m = d.part('LM13700MX/NOPB', 'U1', centre, unit=ref_unit, ref_at=(-2, -9.5, 'l'), hide_value=True)
    o = OTA[ref_unit]
    xn, yn = d.xy(m, o['n']); xp, yp = d.xy(m, o['p'])
    d.w((m, o['n']), (XR, yn), (XR, YN)); d.w((m, o['p']), (XR, yp), (XR, YP))
    return m, o


def rb_pair(d, refs, x_n, x_p, x_t, YN, YP, trim_note, val):
    """Equal Rb to ground on both inputs. Offset null: a 500k trimmer across the rail feeds a few uA into IN+ through 100k."""
    rn, rp, rt, rv = refs
    d.r_gnd(rn, val, (x_n, YN + 1)); d.w((x_n, YN), (x_n, YN + 1))
    d.r_gnd(rp, val, (x_p, YP + 1)); d.w((x_p, YP), (x_p, YP + 1))
    r = d.R(rt, '100k', (x_t, YP + 1), 270, pin_at='1'); d.w((x_t, YP), (r, '1'))
    xb, yb = d.xy(r, '2')
    t = d.part('3362P-1-504', rv, (xb, yb + 1), pin_at='2', value=trim_note, ref_at=(-12, 5.2, 'l'), val_at=(-12, 7.4, 'l'))
    d.w((r, '2'), (t, '2'))
    x1, y1 = d.xy(t, '1'); x3, y3 = d.xy(t, '3')
    d.pwr('VCC', (x1, y1), rot=90); d.w((t, '3'), (x3, y3 + 1.5)); d.gnd((x3, y3 + 1.5))


def draw(proj):
    sh = proj.sheet('SVF', 'svf.kicad_sch', 'State-variable filter, 20 Hz to 20 kHz, self-oscillating', paper='A3')
    d = Draw(sh)
    TL = 'TLV9002IDDFR'
    YN, YP, YI = 30, 52, 22       # IN- row, IN+ row, IABC bus

    # =================================================================== integrator 1
    d.block((6, 5), (82, 70), 'Integrator 1: BP = integral of (IN - LP - d x BP)')
    m1, o1 = integrator(d, 1, (52, 40), YN, YP, 45)
    # IN- side: three inputs on a bus
    BN = 30
    d.w((45, YN), (BN, YN)); d.w((BN, 16), (BN, YN))
    d.lab('LP', (12, YN)); rfb = d.R('R40', '6.8k', (22, YN)); d.w((12, YN), (rfb, '1')); d.w((rfb, '2'), (BN, YN))
    d.lab('QB', (12, 22)); rq = d.R('R41', '4.7k', (22, 22)); d.w((12, 22), (rq, '1')); d.w((rq, '2'), (BN, 22))
    d.lab('LIM', (12, 16)); rl = d.R('R42', '10k', (20, 16)); d.w((12, 16), (rl, '1'))
    cl = d.C('C34', '1u', (26, 16), 0, diel='X5R', vmin=16); d.w((rl, '2'), (cl, '1')); d.w((cl, '2'), (BN, 16))
    d.t('damping (RES pot)', (16.5, 25.4)); d.t('limiter current (below). C34 blocks the DC between\nVREF and the input node (1.68 V)', (12, 12))
    # IN+ side
    BP_ = 30
    d.w((45, YP), (BP_, YP)); d.w((BP_, YP), (BP_, 66))
    d.hl('AUDIO_IN', (7, YP), 'input'); cin = d.C('C30', '22u', (10, YP), 0, diel='X5R', pkg='0805', vmin=16)
    d.w((7, YP), (cin, '1')); rser = d.R('R66', '2.2k', (15, YP)); d.w((cin, '2'), (rser, '1'))
    rin = d.R('R43', '5.6k', (24, YP)); d.w((rser, '2'), (rin, '1')); d.w((rin, '2'), (BP_, YP))
    d.lab('AIN', (18.5, YP))
    rsh = d.R('R67', '2.2k', (18, YP + 2), 270, pin_at='1', lab='vl'); d.w((18, YP), (rsh, '1'))
    d.pwr('VREF', (14, 59), rot=90); rbal = d.R('R44', '4.7k', (24, 59)); d.w((14, 59), (rbal, '1')); d.w((rsh, '2'), (18, 59)); d.w((rbal, '2'), (BP_, 59))
    d.lab('BP', (12, 66)); rpf = d.R('R45', '100k', (24, 66)); d.w((12, 66), (rpf, '1')); d.w((rpf, '2'), (BP_, 66))
    d.t('balances R41', (21, 62.4)); d.t('6.8 % positive feedback (R78 takes back 2.9 %): starts the oscillation', (10, 69.2))
    rb_pair(d, ('R46', 'R47', 'R57', 'RV5'), 36, 35, 41, YN, YP, '500k  NULL 1', '30k')
    # diode bias and IABC
    xd, yd = d.xy(m1, o1['db']); d.w((m1, o1['db']), (xd - 4, yd)); d.hl('ID_SVF1', (xd - 4, yd), 'input')
    xa, ya = d.xy(m1, o1['abc']); d.w((m1, o1['abc']), (xa, YI))
    # integrating capacitor and buffer
    xo, yo = d.xy(m1, o1['out'])
    b1 = d.part(TL, 'U3', (xo + 12, yo - 1), unit=1, ref_at=(1.5, -5.6, 'l'), val_at=(1.5, 5.6, 'l'))
    d.w((m1, o1['out']), (b1, OPA[1]['p']))
    c1 = d.C('C31', '220p', (xo + 4, yo + 1), 270, diel='C0G', pin_at='1'); d.w((xo + 4, yo), (c1, '1'))
    d.r_gnd('R48', '820R', d.xy(c1, '2'))
    xb, yb = d.xy(b1, OPA[1]['out']); xbn, ybn = d.xy(b1, OPA[1]['n'])
    d.w((b1, OPA[1]['n']), (xbn - 1.5, ybn), (xbn - 1.5, ybn - 8), (xb + 2, ybn - 8), (xb + 2, yb), (b1, OPA[1]['out']))
    d.pwr('VCC', (b1, '8')); d.gnd((b1, '4'))
    XBP = xb + 2
    d.lab('BP', (XBP + 1, yb))

    # =================================================================== integrator 2
    d.block((86, 5), (158, 70), 'Integrator 2: LP = integral of BP')
    m2, o2 = integrator(d, 2, (112, 40), YN, YP, 105)
    r2 = d.R('R50', '13k', (93, YP)); d.w((XBP, yb), (90, yb), (90, YP), (r2, '1')); d.w((r2, '2'), (105, YP))
    d.lab('BPN', (88, YN)); rd2 = d.R('R51', '13k', (93, YN)); d.w((88, YN), (rd2, '1')); d.w((rd2, '2'), (105, YN))
    d.t('driven differentially (BP and -BP): the\ninput nodes do not move with the signal', (88, YN - 4.5))
    rb_pair(d, ('R52', 'R53', 'R58', 'RV6'), 97, 97, 102, YN, YP, '500k  NULL 2', '12k')
    xd2, yd2 = d.xy(m2, o2['db']); d.w((m2, o2['db']), (xd2 - 4, yd2)); d.hl('ID_SVF2', (xd2 - 4, yd2), 'input')
    xa2, ya2 = d.xy(m2, o2['abc']); d.w((m2, o2['abc']), (xa2, YI), (xa, YI))
    d.w((xa, YI), (xa - 6, YI)); d.hl('IABC_F', (xa - 6, YI), 'input')
    d.t('one expo current, shared by both bias pins (same die)', (xa + 2, YI - 0.6))
    xo2, yo2 = d.xy(m2, o2['out'])
    b2 = d.part(TL, 'U3', (xo2 + 12, yo2 - 1), unit=2, ref_at=(1.5, 3.4, 'l'), hide_value=True)
    d.w((m2, o2['out']), (b2, OPA[2]['p']))
    c2 = d.C('C32', '220p', (xo2 + 4, yo2 + 1), 270, diel='C0G', pin_at='1'); d.w((xo2 + 4, yo2), (c2, '1'))
    d.r_gnd('R54', '820R', d.xy(c2, '2'))
    xl, yl = d.xy(b2, OPA[2]['out']); xln, yln = d.xy(b2, OPA[2]['n'])
    d.w((b2, OPA[2]['n']), (xln - 1.5, yln), (xln - 1.5, yln - 5), (xl + 2, yln - 5), (xl + 2, yl), (b2, OPA[2]['out']))
    XLP = xl + 2
    d.lab('LP', (XLP + 1, yl))
    d.t('R48/R54: phase lead that cancels the\nbuffers\' and OTAs\' lag at 20 kHz', (xo2 + 6, yo2 + 12))

    # =================================================================== outputs
    for k, (net, x0, y0, ref, hname) in enumerate((('LP', XLP, yl, 'R55', 'LP_OUT'), )):
        pass
    d.w((XLP, yl), (150, yl)); d.hl('LP', (150, yl), 'output', rot=0)
    ro = d.R('R55', '1k', (146, yl + 6)); d.w((142, yl), (142, yl + 6), (ro, '1')); d.w((ro, '2'), (150, yl + 6)); d.hl('LP_OUT', (150, yl + 6), 'output', rot=0)
    d.w((XBP, yb), (XBP, yb + 24), (XBP + 2, yb + 24)); d.hl('BP', (XBP + 2, yb + 24), 'output', rot=0)
    rbo = d.R('R56', '1k', (XBP - 2, yb + 28)); d.w((XBP, yb + 24), (XBP, yb + 28)) if False else None
    rbo.at = rbo.at
    xr1, yr1 = d.xy(rbo, '1')
    d.w((XBP, yb + 24), (XBP - 6, yb + 24), (XBP - 6, yr1), (rbo, '1')); d.w((rbo, '2'), (XBP + 2, yr1)); d.hl('BP_OUT', (XBP + 2, yr1), 'output', rot=0)

    # =================================================================== resonance
    d.block((6, 74), (44, 110), 'Resonance: d = 1.45 x wiper')
    d.lab('BP', (10, 96))
    rv7 = d.part('RK09L1140A2U', 'RV7', (16, 88), rot=270, pin_at='3', value='10k lin  RES', ref_at=(5, 7.4, 'l'), val_at=(5, 9.6, 'l'))
    d.pwr('VREF', (rv7, '3'))
    x1, y1 = d.xy(rv7, '1'); d.w((rv7, '1'), (x1, 96), (10, 96))
    x4, y4 = d.xy(rv7, '4'); d.w((rv7, '4'), (x4 - 2, y4), (x4 - 2, y4 + 2)); d.gnd((x4 - 2, y4 + 2))
    qb = d.part(TL, 'U4', (30, 91), unit=2, mirror='x', ref_at=(1.5, 3.4, 'l'), hide_value=True)
    d.w((rv7, '2'), (qb, OPA[2]['p']))
    xq, yq = d.xy(qb, OPA[2]['out']); xqn, yqn = d.xy(qb, OPA[2]['n'])
    d.w((qb, OPA[2]['n']), (xqn - 1.5, yqn), (xqn - 1.5, yqn + 4), (xq + 2, yqn + 4), (xq + 2, yq), (qb, OPA[2]['out']))
    d.w((xq + 2, yq), (xq + 4, yq)); d.lab('QB', (xq + 4, yq))
    d.t('CW = more resonance. Fully CW the wiper\nsits at VREF, damping is zero and R45\ntakes over: the loop oscillates.', (8, 107))

    # =================================================================== limiter drive and BP inverter
    d.block((46, 74), (84, 110), 'Limiter (x2, D2/D3) and -BP')
    la = d.part(TL, 'U10', (60, 86), unit=2, mirror='x', ref_at=(1.5, 3.4, 'l'), hide_value=True)
    d.lab('BP', (50, 85)); d.w((50, 85), (la, OPA[2]['p']))
    xln, yln = d.xy(la, OPA[2]['n']); xlo, ylo = d.xy(la, OPA[2]['out'])
    rf = d.R('R68', '10k', (60, yln + 4), lab='hb'); d.w((la, OPA[2]['n']), (54, yln), (54, yln + 4), (rf, '1')); d.w((rf, '2'), (66, yln + 4), (66, ylo), (la, OPA[2]['out']))
    rg = d.R('R69', '10k', (50, yln + 4), lab='hb'); d.w((54, yln + 4), (rg, '2')); d.pwr('VREF', (47, yln + 4), rot=90); d.w((47, yln + 4), (rg, '1'))
    dA = d.D('1N4148WS', 'D2', (72, ylo)); dB = d.D('1N4148WS', 'D3', (72, ylo - 3.5), rot=180, lab='ha')
    d.w((66, ylo), (dA, '1')); d.w((dA, '1'), (70, ylo - 3.5), (dB, '2')); d.w((dA, '2'), (74, ylo - 3.5), (dB, '1'))
    d.w((dA, '2'), (78, ylo)); d.lab('LIM', (78, ylo))
    rbl = d.R('R78', '470k', (72, ylo + 3), lab='hb'); d.w((70, ylo), (70, ylo + 3), (rbl, '1')); d.w((rbl, '2'), (74, ylo + 3), (74, ylo))
    iv = d.part(TL, 'U10', (72, 102), unit=1, ref_at=(1.5, -5.6, 'l'), val_at=(1.5, 5.6, 'l'))
    d.pwr('VCC', (iv, '8')); d.gnd((iv, '4'))
    xin, yin = d.xy(iv, OPA[1]['n']); xip, yip = d.xy(iv, OPA[1]['p']); xio, yio = d.xy(iv, OPA[1]['out'])
    d.lab('BP', (50, yin)); ri = d.R('R59', '10k', (56, yin)); d.w((50, yin), (ri, '1')); d.w((ri, '2'), (iv, OPA[1]['n']))
    d.w((iv, OPA[1]['p']), (xip - 1.5, yip)); d.pwr('VREF', (xip - 1.5, yip), rot=90)
    rfi = d.R('R49', '10k', (72, yin - 6.5), lab='ha'); d.w((64, yin), (64, yin - 6.5), (rfi, '1')); d.w((rfi, '2'), (xio + 2, yin - 6.5), (xio + 2, yio), (iv, OPA[1]['out']))
    d.w((xio + 2, yio), (xio + 4, yio)); d.lab('BPN', (xio + 4, yio))
    d.t('Diodes see 2 x BP, so the sine settles near 0.15 V peak:\nsmall enough to keep every OTA node inside its window.\nR78 defines the DC across the diodes (settles in 0.5 s).', (47, 80.5))

    # =================================================================== HP summer
    d.block((86, 74), (140, 110), 'High-pass output: HP = IN - LP - d x BP')
    hp = d.part(TL, 'U4', (120, 93), unit=1, ref_at=(1.5, -5.6, 'l'), val_at=(1.5, 5.6, 'l'))
    d.pwr('VCC', (hp, '8')); d.gnd((hp, '4'))
    xn, yn = d.xy(hp, OPA[1]['n']); xp, yp = d.xy(hp, OPA[1]['p']); xh, yh = d.xy(hp, OPA[1]['out'])
    XS = 110
    d.w((hp, OPA[1]['n']), (XS, yn))
    d.lab('LP', (92, yn)); r60 = d.R('R60', '100k', (102, yn)); d.w((92, yn), (r60, '1')); d.w((r60, '2'), (XS, yn))
    d.lab('QB', (92, yn - 6)); r61 = d.R('R61', '69.8k', (102, yn - 6)); d.w((92, yn - 6), (r61, '1')); d.w((r61, '2'), (XS, yn - 6), (XS, yn))
    r62 = d.R('R62', '100k', (120, yn - 11), lab='ha'); d.w((XS, yn - 6), (XS, yn - 11), (r62, '1')); d.w((r62, '2'), (xh + 2, yn - 11), (xh + 2, yh), (hp, OPA[1]['out']))
    d.lab('AIN', (92, yp + 4)); r63 = d.R('R63', '95.3k', (102, yp + 4)); d.w((92, yp + 4), (r63, '1')); d.w((r63, '2'), (XS, yp + 4), (XS, yp), (hp, OPA[1]['p']))
    r64 = d.R('R64', '40.2k', (XS, yp + 5), 270, pin_at='1'); d.w((XS, yp + 4), (r64, '1'))
    x64, y64 = d.xy(r64, '2'); d.w((r64, '2'), (x64 + 3, y64)); d.pwr('VREF', (x64 + 3, y64), rot=270)
    r65 = d.R('R65', '1k', (xh + 8, yh)); d.w((xh + 2, yh), (r65, '1')); d.w((r65, '2'), (xh + 12, yh)); d.hl('HP_OUT', (xh + 12, yh), 'output', rot=0)

    # =================================================================== U1 power, unused buffers, decoupling
    d.block((142, 74), (160, 110), 'U1 supply')
    pw = d.part('LM13700MX/NOPB', 'U1', (146, 86), unit=5, ref_at=(3.5, -1.2, 'l'), val_at=(-6, 9, 'l'))
    d.pwr('VCC', (pw, '11')); d.gnd((pw, '6'))
    for k, (un, x) in enumerate(((3, 148), (4, 156))):
        bu = d.part('LM13700MX/NOPB', 'U1', (x, 102), unit=un, ref_at=(-4, -6.5, 'l'), hide_value=True)
        for pn in bu.pins():
            d.nc((bu, pn))
    decouple(d, 'C33', (154, 80)); d.t('U1', (156.5, 82.5))
    d.t('buffers unused', (144, 108.5))
    decouple(d, 'C35', (90, 103.5)); d.t('U3', (92.5, 106))
    decouple(d, 'C36', (97, 103.5)); d.t('U4', (99.5, 106))
    decouple(d, 'C37', (104, 103.5)); d.t('U10', (106.5, 106))

    d.t('Signal levels: outputs are centred on VREF (1.40 V); the OTA input nodes sit at 1.68 V. AUDIO_IN 0.7 V p-p nominal is halved by R66/R67 inside; the limiter starts above ~0.13 V peak at BP.\n'
        'R66/R67 also give integrator 1 the same source impedance whether or not anything is plugged in, so the loop balance and the self-oscillation do not depend on the source.\n'
        'Cutoff: f = IABC / (2 pi x 220 pF x 323 uA x 6.8k) = 20 kHz at 60 uA per OTA, 20 Hz at 60 nA. No temperature term.\n'
        'RV5 / RV6 null each OTA\'s offset: with RES fully CCW and no input, set LP (RV5) and BP (RV6) to VREF within 2 mV.', (6, 115.3))
    return sh
