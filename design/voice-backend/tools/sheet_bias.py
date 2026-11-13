"""Bias: the 2.5 V signal reference and the servo that sets every linearizing-diode current."""
from common import *


def draw(proj):
    sh = proj.sheet('Bias', 'bias.kicad_sch', 'Bias: VREF and diode-bias current sources', paper='A4')
    d = Draw(sh)
    U5 = 'TLV9002IDDFR'

    # ---- VREF
    d.block((6, 8), (56, 44), 'VREF = VCC / 2 = 1.40 V, buffered')
    d.pwr('VCC', (14, 17))
    r5 = d.R('R5', '100k', (14, 17), 270, pin_at='1')
    r6 = d.R('R6', '100k', (14, 23), 270, pin_at='1'); d.gnd((r6, '2'))
    d.w((r5, '2'), (r6, '1'))
    d.c_gnd('C11', '1u', (20, 23), diel='X5R', vmin=16); d.w((14, 22), (20, 22), (20, 23))
    a = d.part(U5, 'U5', (32, 23), unit=1, ref_at=(1.5, -5.6, 'l'), val_at=(1.5, 5.6, 'l'))
    d.w((20, 22), (24, 22), (24, 24), (a, OPA[1]['p']))
    d.w((a, OPA[1]['n']), (26, 22), (26, 14), (38, 14), (38, 23), (a, OPA[1]['out']))
    d.pwr('VCC', (a, '8')); d.gnd((a, '4'))
    r7 = d.R('R7', '10R', (42, 23)); d.w((38, 23), (r7, '1')); d.w((r7, '2'), (51, 23))
    d.pwr('VREF', (47, 23)); d.pwr('PWR_FLAG', (51, 23))
    d.t('All audio signals are centred on VREF. No capacitor on this node, and only 10 ohms (R7, which\nisolates the buffer from trace capacitance): a stiff VREF is what keeps signal currents\nreturned here from coupling between stages.', (7, 41.5))
    decouple(d, 'C13', (48, 30))
    d.t('U5', (50.5, 32.5))

    # ---- diode-bias servo
    d.block((60, 8), (112, 44), 'Linearizing-diode bias: 323 uA sources')
    d.pwr('VCC', (66, 17))
    r8 = d.R('R8', '3.6k', (66, 17), 270, pin_at='1', lab='vl')
    r9 = d.R('R9', '100k', (66, 23), 270, pin_at='1', lab='vl'); d.gnd((r9, '2'))
    d.w((r8, '2'), (r9, '1'))
    c14 = d.C('C14', '100n', (70, 17.5), 270, pin_at='1')
    d.w((66, 17), (70, 17), (c14, '1')); d.w((c14, '2'), (70, 22), (66, 22))
    d.lab('VBR', (70.5, 22))
    b = d.part(U5, 'U5', (80, 23), unit=2, ref_at=(1.5, 3.4, 'l'), hide_value=True)
    d.w((70, 22), (73, 22), (73, 24), (b, OPA[2]['p']))
    r10 = d.R('R10', '100R', (88, 23)); d.w((b, OPA[2]['out']), (r10, '1'))
    qa = d.part('DMMT3906W-7-F', 'Q2', (96, 23), rot=180, unit=1, ref_at=(-6.5, -1, 'l'), hide_value=True)
    qb = d.part('DMMT3906W-7-F', 'Q2', (104, 23), mirror='x', unit=2, ref_at=(3.6, -1, 'l'), val_at=(-14, 9.5, 'l'))
    d.w((qa, PNP2[1]['b']), (qb, PNP2[2]['b']))
    d.w((r10, '2'), (91, 23), (91, 33), (100, 33), (100, 23))
    d.w((100, 33), (108, 33)); d.hl('VBL', (108, 33), 'output', rot=0)
    xe, ye = d.xy(qa, PNP2[1]['e'])
    r11 = d.R('R11', '300R', (xe, ye - 6), 270, pin_at='1', lab='vl'); d.pwr('VCC', (r11, '1')); d.w((r11, '2'), (qa, PNP2[1]['e']))
    d.w((xe, ye - 1), (75, ye - 1), (75, 22), (b, OPA[2]['n']))
    d.lab('E1', (84, ye - 1))
    xf_, yf_ = d.xy(qb, PNP2[2]['e'])
    r12 = d.R('R12', '300R', (xf_, yf_ - 6), 270, pin_at='1'); d.pwr('VCC', (r12, '1')); d.w((r12, '2'), (qb, PNP2[2]['e']))
    xc, yc = d.xy(qa, PNP2[1]['c']); d.w((qa, PNP2[1]['c']), (xc, yc + 3)); d.hl('ID_SVF1', (xc, yc + 3), 'output', rot=270)
    xc, yc = d.xy(qb, PNP2[2]['c']); d.w((qb, PNP2[2]['c']), (xc, yc + 3)); d.hl('ID_SVF2', (xc, yc + 3), 'output', rot=270)
    d.t('U5B holds E1 at VBR = VCC x 100k/103.6k, so 97 mV sits across R11:\n'
        'ID = 97 mV / 300R = 323 uA, flat with temperature and tracking VCC.\n'
        'Part of it returns to VREF through the input resistors; the rest, through Rb, holds the OTA inputs at 1.68 V.\n'
        'Q2B, Q5 (VCA) and Q6 (CV) share the base line VBL and copy it.', (61, 42.5))

    d.t('Two levels on a 2.8 V rail (doc/01_headroom_2v8.png): signals and OTA outputs are centred on VREF = 1.40 V (output window 0.8 to 2.0 V);\n'
        'the OTA input nodes sit higher, at 1.68 V, because the input stage needs 1.5 V at room temperature and 1.6 V at 0 C to stay clean.\n'
        'Why current sources: each LM13700 input pair is linearized by its diodes, and the stage gain is IABC / ID.\n'
        'A resistor-fed ID would move with the signal (2nd harmonic) and with the diode drop (temperature).\n'
        'With ID fixed, the integrators and the VCA have no kT/q term left in their gain.', (6, 52))
    return sh
