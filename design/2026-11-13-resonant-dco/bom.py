#!/usr/bin/env python3
"""Every part the design uses, and a check that each is in the parts library.

    python3 bom.py            print the list
    python3 bom.py --check    exit non-zero if a part is not in the library
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, '..', '..', 'parts')

# (references, MPN, quantity for eight voices, what it does)
BOM = [
    # ---- each voice (x8)
    ('U1..U8',    'LM13700MX/NOPB',     8, 'the two integrators of each voice (both halves of one package)'),
    ('U9..U12',   'LM13700MX/NOPB',     4, 'resonance amplifiers, two voices to a package'),
    ('U13..U22',  'TLV9064IDR',        10, 'per voice: bp and lp followers, and the three hold amplifiers (5 of 40 sections each)'),
    ('S1..S16',   '74LVC1G3157GW,125', 16, 'reset switches, one on each integrator capacitor'),
    ('Q1..Q8',    'BC856B',             8, 'resonance current source'),
    ('C1,C2 x8',  'GRM1885C1H222JA01D', 16, 'integrator capacitors, 2.2 nF C0G'),
    ('CH x24',    'C2012C0G1H333JT000N', 24, 'hold capacitors for the three control voltages, 33 nF C0G'),
    ('C3 x8',     'GCM1885C2A221JA16D',  8, '220 pF C0G, resonance current source compensation'),
    ('C4 x8',     'CL21B105KBFNNNE',     8, '1 uF, stiffens the lp reset level'),
    ('R1,R5,R8 x8',  '0603WAF2202T5E', 24, '22k, top of the three input attenuators'),
    ('R2,R3,R6,R7,R9,R10 x8', '0603WAF3900T5E', 48, '390 ohm, bottom of the attenuators and the matching resistors'),
    ('R4 x8',     '0603WAF3004T5E',     8, '3 M, the fixed regeneration that cancels the integrators\' own loss'),
    ('R11 x8',    '0603WAF1002T5E',     8, '10k, resonance source base'),
    ('R12 x8',    '0603WAF1202T5E',     8, '12k, sets the resonance current'),
    ('R13 x8',    '0603WAF470JT5E',     8, '47 ohm, isolates the level hold amplifier from C4'),
    ('R40..R47',  '0603WAF4702T5E',     8, '47k, each voice into the mixer'),
    # ---- shared
    ('U23',       'TLV9064IDR',         1, 'centre reference, resonance-source top reference, bp level buffer, mixer'),
    ('U24',       'STM32G474RET6',      1, 'the microcontroller'),
    ('Y1',        'X322516MLB4SI',      1, '16 MHz crystal, +-10 ppm, +-20 ppm over temperature'),
    ('C50,C51',   '0402CG120J500NT',    2, '12 pF crystal load capacitors'),
    ('U25..U27',  'TMUX1308PWR',        3, 'control-voltage multiplexers: frequency, resonance, level'),
    ('U28..U30',  'TMUX1308PWR',        3, 'measurement multiplexers: lp, bp, reset pulse of the voice being tuned'),
    ('R30,R31',   '0603WAF1002T5E',     2, '10k, centre = VREF+/2'),
    ('R32',       '0603WAF3301T5E',     1, '3.3k, with R33 makes 1.80 V'),
    ('R33',       '0603WAF2402T5E',     1, '24k'),
    ('R35',       '0603WAF1001T5E',     1, '1k, filters the bp level'),
    ('R34',       '0603WAF220JT5E',     1, '22 ohm, bp level buffer into C32'),
    ('R48',       '0603WAF6201T5E',     1, '6.2k, mixer feedback'),
    ('R49',       '0603WAF1003T5E',     1, '100k, output'),
    ('C30,C31',   'CC0603KRX7R9BB104',  2, '100 nF on the two reference dividers'),
    ('C32,C41',   'CL21A106KAYNNNE',    2, '10 uF: bp level reservoir, output coupling'),
    ('C33',       '0402B102K500NT',     1, '1 nF'),
    ('C40',       'CL10C101JB8NNNC',    1, '100 pF, mixer'),
    # ---- power
    ('U31',       'AP3012KTR-G1',       1, 'boost converter, cell to 6.6 V, 1.5 MHz'),
    ('L1',        'FNR3015S100MT',      1, '10 uH, 0.92 A saturation'),
    ('D1',        'B5819WS',            1, 'boost rectifier'),
    ('D2,D3',     'BAT54WS',            2, 'charge pump off the switch node: the negative rail'),
    ('R60',       '0603WAF4302T5E',     1, '43k, boost feedback'),
    ('R61',       '0603WAF1002T5E',     1, '10k, boost feedback'),
    ('U32',       'LDL1117S33R',        1, '3.3 V for the analog CMOS parts, from the boost rail'),
    ('U33',       'LP5907MFX-3.3/NOPB', 1, '3.3 V for the microcontroller, from the cell'),
    ('R62,R63',   '0603WAF470KT5E',     2, '4.7 ohm, V+ and V- filters'),
    ('C60,C61',   'TAJB476K010RNJ',     2, '47 uF, V+ and V- filters'),
    ('C62..C66',  'CL21A106KAYNNNE',    5, '10 uF: cell, boost output, pump reservoir, regulator outputs'),
    ('C67',       'CL21B105KBFNNNE',    1, '1 uF pump flying capacitor'),
    ('C68',       'CL10A105KB8NNNC',    1, '1 uF on VREF+'),
    ('FB1',       'BLM18PG121SN1D',     1, 'ferrite, VDD to VDDA'),
    ('C70..',     'CC0603KRX7R9BB104', 44, '100 nF decoupling, one a supply pin'),
    # ---- MIDI in
    ('U34',       'H11L1SR2M',          1, 'MIDI input optocoupler'),
    ('D4',        '1N4148WS',           1, 'MIDI input protection'),
    ('R70,R71',   '0603WAF2200T5E',     2, '220 ohm, MIDI input'),
]

NOT_IN_LIBRARY = [
    ('the exponential converter, one per voice', 'Chris\'s; not part of this design'),
]


def folder(mpn):
    return mpn.replace('/', '_').replace(' ', '_')


def main():
    missing = []
    total = 0
    print('%-26s %-22s %4s  %s' % ('reference', 'part', 'qty', 'for'))
    for ref, mpn, qty, what in BOM:
        ok = os.path.exists(os.path.join(LIB, folder(mpn), 'part.json'))
        if not ok:
            missing.append(mpn)
        total += qty
        print('%-26s %-22s %4d  %s%s' % (ref, mpn, qty, what, '' if ok else '   <-- NOT IN THE LIBRARY'))
    kinds = len(set(m for _, m, _, _ in BOM))
    print('\n%d parts of %d kinds, all eight voices' % (total, kinds))
    for what, why in NOT_IN_LIBRARY:
        print('not counted: %s (%s)' % (what, why))
    if '--check' in sys.argv:
        print('PASS: every part is in the library' if not missing else 'FAIL: not in the library: ' + ', '.join(sorted(set(missing))))
        sys.exit(1 if missing else 0)


if __name__ == '__main__':
    main()
