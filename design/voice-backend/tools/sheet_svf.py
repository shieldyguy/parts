"""State-variable filter: two linearized LM13700 integrators, soft amplitude limiter, HP summer."""
from common import *


def integrator(d, ref_unit, centre, YN, YP, XR):
    """Place one OTA half; bring IN- up to row YN and IN+ down to row YP at riser XR. Returns the part and pin map."""
    m = d.part('LM13700MX/NOPB', 'U1', centre, unit=ref_unit, ref_at=(-2, -9.5, 'l'), hide_value=True)
    o = OTA[ref_unit]
    xn, yn = d.xy(m, o['n']); xp, yp = d.xy(m, o['p'])
    d.w((m, o['n']), (XR, yn), (XR, YN)); d.w((m, o['p']), (XR, yp), (XR, YP))
    return m, o


def rb_pair(d, refs, x_n, x_p, YN, YP, trim_note):
    """Rb to ground on both inputs: 24k on IN-, 20k + 10k trimmer on IN+ (offset null by unbalancing the diode currents)."""
    rn, rp, rv = refs
    d.r_gnd(rn, '24k', (x_n, YN + 1)); d.w((x_n, YN), (x_n, YN + 1))
    r = d.R(rp, '20k', (x_p, YP + 1), 270, pin_at='1'); d.w((x_p, YP), (r, '1'))
    trimmer_rheostat(d, rv, d.xy(r, '2'), trim_note)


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
    d.lab('LP', (12, YN)); rfb = d.R('R40', '10k', (22, YN)); d.w((12, YN), (rfb, '1')); d.w((rfb, '2'), (BN, YN))
    d.lab('QB', (12, 22)); rq = d.R('R41', '6.8k', (22, 22)); d.w((12, 22), (rq, '1')); d.w((rq, '2'), (BN, 22))
    d.lab('BP', (7, 16)); dA = d.D('1N4148WS', 'D2', (12, 16)); dB = d.D('1N4148WS', 'D3', (12, 12.5), rot=180, lab='ha')
    d.w((7, 16), (dA, '1')); d.w((dA, '1'), (10, 12.5), (dB, '2')); d.w((dA, '2'), (14, 12.5), (dB, '1'))
    rl = d.R('R42', '47k', (22, 16)); d.w((dA, '2'), (rl, '1')); d.w((rl, '2'), (BN, 16))
    d.t('damping (RES pot)', (16.5, 25.4)); d.t('limiter: adds damping above ~0.4 V', (16, 19.2))
    # IN+ side
    BP_ = 30
    d.w((45, YP), (BP_, YP)); d.w((BP_, YP), (BP_, 66))
    d.hl('AUDIO_IN', (7, YP), 'input'); cin = d.C('C30', '22u', (10, YP), 0, diel='X5R', pkg='0805', vmin=16)
    d.w((7, YP), (cin, '1')); rser = d.R('R66', '2.2k', (15, YP)); d.w((cin, '2'), (rser, '1'))
    rin = d.R('R43', '9.1k', (24, YP)); d.w((rser, '2'), (rin, '1')); d.w((rin, '2'), (BP_, YP))
    d.lab('AIN', (18.5, YP))
    rsh = d.R('R67', '2.2k', (18, YP + 2), 270, pin_at='1', lab='vl'); d.w((18, YP), (rsh, '1'))
    d.pwr('VREF', (14, 59), rot=90); rbal = d.R('R44', '6.8k', (24, 59)); d.w((14, 59), (rbal, '1')); d.w((rsh, '2'), (18, 59)); d.w((rbal, '2'), (BP_, 59))
    d.lab('BP', (12, 66)); rpf = d.R('R45', '200k', (24, 66)); d.w((12, 66), (rpf, '1')); d.w((rpf, '2'), (BP_, 66))
    d.t('balances R41', (21, 62.4)); d.t('5 % positive feedback: starts the oscillation', (10, 69.2))
    rb_pair(d, ('R46', 'R47', 'RV5'), 38, 38, YN, YP, '10k  NULL 1')
    # diode bias and IABC
    xd, yd = d.xy(m1, o1['db']); d.w((m1, o1['db']), (xd - 4, yd)); d.hl('ID_SVF1', (xd - 4, yd), 'input')
    xa, ya = d.xy(m1, o1['abc']); d.w((m1, o1['abc']), (xa, YI))
    # integrating capacitor and buffer
    xo, yo = d.xy(m1, o1['out'])
    b1 = d.part(TL, 'U3', (xo + 12, yo - 1), unit=1, ref_at=(1.5, -5.6, 'l'), val_at=(1.5, 5.6, 'l'))
    d.w((m1, o1['out']), (b1, OPA[1]['p']))
    c1 = d.C('C31', '330p', (xo + 4, yo + 1), 270, diel='C0G', pin_at='1'); d.w((xo + 4, yo), (c1, '1'))
    d.r_gnd('R48', '470R', d.xy(c1, '2'))
    xb, yb = d.xy(b1, OPA[1]['out']); xbn, ybn = d.xy(b1, OPA[1]['n'])
    d.w((b1, OPA[1]['n']), (xbn - 1.5, ybn), (xbn - 1.5, ybn - 8), (xb + 2, ybn - 8), (xb + 2, yb), (b1, OPA[1]['out']))
    d.pwr('+5V', (b1, '8')); d.gnd((b1, '4'))
    XBP = xb + 2
    d.lab('BP', (XBP + 1, yb))

    # =================================================================== integrator 2
    d.block((86, 5), (158, 70), 'Integrator 2: LP = integral of BP')
    m2, o2 = integrator(d, 2, (112, 40), YN, YP, 105)
    r2 = d.R('R50', '10k', (96, YP)); d.w((XBP, yb), (90, yb), (90, YP), (r2, '1')); d.w((r2, '2'), (105, YP))
    d.pwr('VREF', (90, YN), rot=90); rd2 = d.R('R51', '10k', (96, YN)); d.w((90, YN), (rd2, '1')); d.w((rd2, '2'), (105, YN))
    rb_pair(d, ('R52', 'R53', 'RV6'), 102, 102, YN, YP, '10k  NULL 2')
    xd2, yd2 = d.xy(m2, o2['db']); d.w((m2, o2['db']), (xd2 - 4, yd2)); d.hl('ID_SVF2', (xd2 - 4, yd2), 'input')
    xa2, ya2 = d.xy(m2, o2['abc']); d.w((m2, o2['abc']), (xa2, YI), (xa, YI))
    d.w((xa, YI), (xa - 6, YI)); d.hl('IABC_F', (xa - 6, YI), 'input')
    d.t('one expo current, shared by both bias pins (same die)', (xa + 2, YI - 0.6))
    xo2, yo2 = d.xy(m2, o2['out'])
    b2 = d.part(TL, 'U3', (xo2 + 12, yo2 - 1), unit=2, ref_at=(1.5, 3.4, 'l'), hide_value=True)
    d.w((m2, o2['out']), (b2, OPA[2]['p']))
    c2 = d.C('C32', '330p', (xo2 + 4, yo2 + 1), 270, diel='C0G', pin_at='1'); d.w((xo2 + 4, yo2), (c2, '1'))
    d.r_gnd('R54', '470R', d.xy(c2, '2'))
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
    d.block((6, 74), (62, 110), 'Resonance: d = 1.47 x wiper (Q 0.7 up to self-oscillation)')
    d.lab('BP', (10, 96))
    rv7 = d.part('RK09L1140A2U', 'RV7', (16, 88), rot=270, pin_at='3', value='10k lin  RES', ref_at=(5, 7.4, 'l'), val_at=(5, 9.6, 'l'))
    d.pwr('VREF', (rv7, '3'))
    x1, y1 = d.xy(rv7, '1'); d.w((rv7, '1'), (x1, 96), (10, 96))
    x4, y4 = d.xy(rv7, '4'); d.w((rv7, '4'), (x4 - 2, y4), (x4 - 2, y4 + 2)); d.gnd((x4 - 2, y4 + 2))
    qb = d.part(TL, 'U4', (34, 91), unit=2, mirror='x', ref_at=(1.5, 3.4, 'l'), hide_value=True)
    d.w((rv7, '2'), (qb, OPA[2]['p']))
    xq, yq = d.xy(qb, OPA[2]['out']); xqn, yqn = d.xy(qb, OPA[2]['n'])
    d.w((qb, OPA[2]['n']), (xqn - 1.5, yqn), (xqn - 1.5, yqn + 4), (xq + 2, yqn + 4), (xq + 2, yq), (qb, OPA[2]['out']))
    d.w((xq + 2, yq), (xq + 5, yq)); d.lab('QB', (xq + 5, yq))
    d.t('CW = more resonance.\nFully CW the wiper sits at VREF, damping is zero and\nR45 takes over: the loop oscillates and D2/D3/R42\nhold the amplitude near 0.47 V peak.', (26, 105))

    # =================================================================== HP summer
    d.block((66, 74), (122, 110), 'High-pass output: HP = IN - LP - d x BP')
    hp = d.part(TL, 'U4', (100, 93), unit=1, ref_at=(1.5, -5.6, 'l'), val_at=(1.5, 5.6, 'l'))
    d.pwr('+5V', (hp, '8')); d.gnd((hp, '4'))
    xn, yn = d.xy(hp, OPA[1]['n']); xp, yp = d.xy(hp, OPA[1]['p']); xh, yh = d.xy(hp, OPA[1]['out'])
    XS = 90
    d.w((hp, OPA[1]['n']), (XS, yn))
    d.lab('LP', (72, yn)); r60 = d.R('R60', '100k', (82, yn)); d.w((72, yn), (r60, '1')); d.w((r60, '2'), (XS, yn))
    d.lab('QB', (72, yn - 6)); r61 = d.R('R61', '68k', (82, yn - 6)); d.w((72, yn - 6), (r61, '1')); d.w((r61, '2'), (XS, yn - 6), (XS, yn))
    r62 = d.R('R62', '100k', (100, yn - 11), lab='ha'); d.w((XS, yn - 6), (XS, yn - 11), (r62, '1')); d.w((r62, '2'), (xh + 2, yn - 11), (xh + 2, yh), (hp, OPA[1]['out']))
    d.lab('AIN', (72, yp + 4)); r63 = d.R('R63', '95.3k', (82, yp + 4)); d.w((72, yp + 4), (r63, '1')); d.w((r63, '2'), (XS, yp + 4), (XS, yp), (hp, OPA[1]['p']))
    r64 = d.R('R64', '40.2k', (XS, yp + 5), 270, pin_at='1'); d.w((XS, yp + 4), (r64, '1'))
    x64, y64 = d.xy(r64, '2'); d.w((r64, '2'), (x64 + 3, y64)); d.pwr('VREF', (x64 + 3, y64), rot=270)
    r65 = d.R('R65', '1k', (xh + 8, yh)); d.w((xh + 2, yh), (r65, '1')); d.w((r65, '2'), (xh + 12, yh)); d.hl('HP_OUT', (xh + 12, yh), 'output', rot=0)

    # =================================================================== U1 power, unused buffers, decoupling
    d.block((126, 74), (158, 110), 'U1 supply, unused buffers')
    pw = d.part('LM13700MX/NOPB', 'U1', (132, 90), unit=5, ref_at=(3.5, -1.2, 'l'), val_at=(3.5, 1.2, 'l'))
    d.pwr('+5V', (pw, '11')); d.pwr('-5V', (pw, '6'))
    for k, (un, x) in enumerate(((3, 144), (4, 152))):
        bu = d.part('LM13700MX/NOPB', 'U1', (x, 99), unit=un, ref_at=(-4, -6.5, 'l'), hide_value=True)
        for pn in bu.pins():
            d.nc((bu, pn))
    decouple(d, 'C33', (142, 80)); decouple(d, 'C34', (150, 84), rail='-5V')
    d.t('U1', (144.5, 82.5)); d.t('U1', (152.5, 86.5))
    decouple(d, 'C35', (74, 104)); d.t('U3', (76.5, 106.5))
    decouple(d, 'C36', (84, 104)); d.t('U4', (86.5, 106.5))

    d.t('Signal levels: all nodes sit at VREF (2.5 V). AUDIO_IN 2 V p-p nominal is halved by R66/R67 to 1 V p-p inside (pass-band gain 0.45); the limiter starts above ~0.4 V peak at BP.\n'
        'R66/R67 also give integrator 1 the same source impedance whether or not anything is plugged in, so the loop balance and the self-oscillation do not depend on the source.\n'
        'Cutoff: f = IABC / (2 pi x 330 pF x 207 uA x 10k) = 20 kHz at 95 uA per OTA, 20 Hz at 95 nA. No temperature term.\n'
        'RV5 / RV6 null each OTA\'s offset: with RES fully CCW and no input, set LP (RV5) and BP (RV6) to VREF within 2 mV.', (6, 115.3))
    return sh
