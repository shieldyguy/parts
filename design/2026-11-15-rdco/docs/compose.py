#!/usr/bin/env python3
"""compose.py — the board's circuit file, rebuilt from its pieces

    python3 docs/compose.py       docs/rdco.txt and build/sch/layout.json from the base and the pastes
                                  (then: sch build docs/rdco.txt --for kicad)

The base is the dsp-g474's own circuit file and drawing, unchanged, so the MCU
side is that board's pin for pin. On it: eight voices (../2026-11-15-rdco-voice)
and four resonance pairs (../2026-11-15-rdco-res) by `sch paste`, library
blocks by `sch paste`, and the few parts no block holds, written here.
Run again after a block changes: nothing is edited by hand downstream of this.
"""
import os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # the design folder: this file lives in docs/ (sch tidy keeps the root clear)
BASE = '/home/user/dsp-g474/design/2026-10-06-dsp-g474'
VOICE = os.path.join(HERE, '..', '2026-11-15-rdco-voice')
RES = os.path.join(HERE, '..', '2026-11-15-rdco-res')
TXT = os.path.join(HERE, 'docs', 'rdco.txt')
PARTS = '/home/user/parts/parts'
sys.path.insert(0, os.path.join(HERE, '..', '2026-11-13-resonant-dco', 'mcu'))


def sh(*a):
    r = subprocess.run(a, cwd=HERE, capture_output=True, text=True)
    if r.returncode or 'refused' in r.stdout + r.stderr:
        sys.exit('FAILED: %s\n%s\n%s' % (' '.join(a), r.stdout[-1500:], r.stderr[-1500:]))
    return r.stdout + r.stderr


def paste(block, name, **wiring):
    out = sh('sch', 'paste', '.', block, *['%s=%s' % (k.replace('P5V', '+5V'), v) for k, v in wiring.items()], '--as', name)
    m = re.search(r'^block %s: (.*)$' % name, out, re.M)
    refs = dict(x.split(' -> ') for x in m.group(1).split(', '))
    print('pasted %-6s %d parts' % (name, len(refs)), flush=True)
    return refs


def have(part):
    assert os.path.isdir(os.path.join(PARTS, part.replace('/', '_'))), 'not in the library: ' + part
    return part


class Refs:
    """The next free R12, C9, U3... after everything pasted."""
    def __init__(self, text):
        self.n = {}
        for m in re.finditer(r'^part ([A-Z]+)(\d+)[A-E]? ', text, re.M):
            self.n[m.group(1)] = max(self.n.get(m.group(1), 0), int(m.group(2)))

    def __call__(self, prefix):
        self.n[prefix] = self.n.get(prefix, 0) + 1
        return '%s%d' % (prefix, self.n[prefix])


def main():
    os.makedirs(os.path.join(HERE, 'docs'), exist_ok=True)
    os.makedirs(os.path.join(HERE, 'build', 'sch'), exist_ok=True)
    s = open(os.path.join(BASE, 'docs', 'dsp-g474.txt')).read()
    s = s.replace('title dsp-g474', 'title rdco: eight-voice resonant DCO on the dsp-g474', 1)
    plan = ('plan RDCO: this board is the dsp-g474 below, pin for pin, with eight analog voices on the pins it leaves\n'
            'plan free (design/BRIEF.md). Each voice (block V1..V8) is two LM13700 integrators that its own timer\n'
            'plan resets once a period; four RES blocks hold the voices\' resonance OTAs, two to a chip. Three\n'
            'plan multiplexers (HMF, HMQ, HML) lay three DAC pins onto the voices\' hold capacitors, three more\n'
            'plan (MLP, MBP, MRST) bring one voice at a time back to two comparators and a capture timer. The\n'
            'plan voices mix into the codec\'s free line inputs (odd left, even right). A 16 MHz crystal holds the\n'
            'plan pitch; a cell, its charger and a 4.4 V boost stand under the dsp-g474\'s +5V rail. Rebuilt by compose.py.\n')
    i = s.index('plan ')
    s = s[:i] + plan + s[i:]
    s = s.replace('power GND +5V VBUS +3V3', 'power GND +5V VBUS +3V3 +3V3A VREF VRS VTOP BAT\nreference VREF down\nreference VRS down\nreference VTOP up\n'
                  '# the cell, the boost and the 5 V rails carry up to half an amp: 20 mil. The analog rail 12.\n'
                  'class PWR 20 +5V VBUS BAT VBOOST BOOST_SW CELL_*\nclass AN 12 +3V3A\n'
                  "# the shared references carry every voice's return current: 16 mil, a tree from the middle of the voice field\n"
                  'class REF 16 VREF VRS VTOP LEVEL2', 1)
    # the review (11/15, finding 7): the DACs are the control voltages now, so VDDA and VREF+ leave the digital rail
    a = 'net +3V3 U1.1 U1.16 U1.32 U1.48 U1.64 U1.28 U1.29 C1.1 C2.1 C3.1 C4.1 C5.1 C6.1'
    assert a in s
    s = s.replace(a, 'net +3V3 U1.1 U1.16 U1.32 U1.48 U1.64 C1.1 C2.1 C3.1 C4.1 C5.1\nnet +3V3A U1.28 U1.29 C6.1     # VREF+ and VDDA, behind the ferrite (block AVDD)')
    open(TXT, 'w').write(s)
    shutil.copy(os.path.join(BASE, 'build', 'sch', 'layout.json'), os.path.join(HERE, 'build', 'sch', 'layout.json'))

    for v in range(1, 9):
        paste(VOICE, 'V%d' % v, VCC='+3V3', CVF_IN='CVF%d' % v, CVQ='CVQ%d' % v, CVL='CVL%d' % v, RESET='RESET%d' % v,
              LEVEL2='LEVEL2', N1P='RES%d' % v, ABC3='IQ%d' % v, LP_OUT='LP%d' % v, BP_OUT='BP%d' % v, BP='RBP%d' % v)
    for k, (a, b) in enumerate(((1, 2), (3, 4), (5, 6), (7, 8))):
        paste(RES, 'RES' + 'ABCD'[k], VCC='+3V3', BPA='RBP%d' % a, N1PA='RES%d' % a, ABC3A='IQ%d' % a,
              BPB='RBP%d' % b, N1PB='RES%d' % b, ABC3B='IQ%d' % b)
    ref = paste('vref-tlv9002-3v3', 'REF', VCC='+3V3A', VREF='VREF')
    for name, d, sig in (('MLP', 'MEAS_LP', 'LP'), ('MBP', 'MEAS_BP', 'BP'), ('MRST', 'MEAS_RST', 'RESET')):
        paste('mux-tmux1308', name, D=d, A0='MEAS_A0', A1='MEAS_A1', A2='MEAS_A2',
              **{'S%d' % i: '%s%d' % (sig, i + 1) for i in range(8)})
    paste('powerin-lipo-pfet', 'CELL', VOUT='BAT')
    boost = paste('boost-ap3012-oled', 'BOOST', P5V='BAT', VOLED='VBOOST', EN='BOOST_EN')

    s = open(TXT).read()

    def drop(s, r):
        """A pasted part taken out again: its part line, its pins on every net, its place in block, near and bypass lines."""
        s, n = re.subn(r'^part %s .*\n' % r, '', s, flags=re.M)
        assert n == 1, r
        s = re.sub(r'^(?:near|bypass) .*\b%s\b.*\n' % r, '', s, flags=re.M)
        s = re.sub(r'^((?:net|block) .*?) %s(?:\.\S+)?(?= |$)' % r, r'\1', s, flags=re.M)
        return s

    def revalue(s, r, part, value, why):
        s, n = re.subn(r'^part %s \S+.*$' % r, 'part %s %s %s          # %s' % (r, have(part), value, why), s, flags=re.M)
        assert n == 1, r
        return s

    # the boost: 4.4 V, under what USB or a dock puts on +5V, and running whenever there is a cell.
    # nSHDN goes straight to BAT: through the block's 100k the pin's 55 uA left it at a third of the
    # cell, under its 1.5 V threshold (the review, finding 1)
    s = revalue(s, boost['R1'], '0603WAF5102T5E', '51kΩ', 'FB top: 1.25 V x (1 + 51k/20k) = 4.44 V (the block has 180k for 12.5 V)')
    s = revalue(s, boost['C2'], '0603CG300J500NT', '30pF', 'across the FB top (the block has 22 pF; 30 pF is on the board already)')
    s = revalue(s, boost['C1'], 'CL10A106KP8NNNC', '10uF', 'input (the block has 4.7 uF; this one is on the board already)')
    s = revalue(s, boost['C3'], 'CL10A106KP8NNNC', '10uF', 'output at 4.4 V (the block has a 50 V part for 12.5 V)')
    # the block's 100k (nSHDN to ground) becomes the top of the cell-sense divider: one end stays on nSHDN,
    # which is BAT now, the other moves from ground to VBAT_SENSE
    r3 = boost['R3']
    s, n = re.subn(r'^(net GND .*?) %s\.2\b' % r3, r'\1', s, flags=re.M)
    assert n == 1
    s = revalue(s, r3, '0603WAF1003T5E', '100kΩ', 'the cell-sense divider\'s top (in the block it held nSHDN low)')
    s = re.sub(r'^flag BOOST_EN .*\n', '', s, flags=re.M)
    s = s.replace('net BOOST_EN ', 'net BAT ', 1)
    s += '\n# nSHDN straight to BAT (above): the boost runs whenever there is a cell. %s then divides the cell for the ADC\nnet VBAT_SENSE %s.2\n' % (r3, r3)

    R = Refs(s)
    u_ref = ref['U1A'][:-1]                      # the reference's TLV9002: its B section makes VTOP
    L = []
    add = L.append
    # ---- VTOP
    ra, rb, c = R('R'), R('R'), R('C')
    add('\n# ---- VTOP: 2.9 V, a fraction of the rail, buffered by the reference op amp\'s other section')
    add('part %sB TLV9002IDDFR                   # VTOP follower' % u_ref)
    add('part %s %s 3.9kΩ            # %s %s: +3V3A x 30k / 33.9k = 2.92 V, both values on the board already' % (ra, have('0603WAF3901T5E'), ra, rb))
    add('part %s %s 30kΩ' % (rb, have('0603WAF3002T5E')))
    add('part %s CC0603KRX7R9BB104 100nF        # across %s' % (c, rb))
    add('net +3V3A %s.1' % ra)
    add('net VTOP_MID %s.2 %s.1 %s.1 %sB.5' % (ra, rb, c, u_ref))
    add('net GND %s.2 %s.2' % (rb, c))
    add('net VTOP %sB.7 %sB.6' % (u_ref, u_ref))
    add('block VTOP %sB %s %s %s' % (u_ref, ra, rb, c))
    add('near %sB.5 %s.1' % (u_ref, c))       # the divider's two resistors are routed: not easy runs as placed (11/15, the near gate)
    # ---- LEVEL2
    r, c = R('R'), R('C')
    add('\n# ---- LEVEL2: what every voice\'s BP is reset to. DAC4 through the chip\'s op amp 4 (PB12), then 4.7k into 10 uF:')
    add('# the op amp is rated for 4k and 50 pF, not a capacitor (the review, finding 4)')
    add('part %s %s 4.7kΩ' % (r, have('0603WAF4701T5E')))
    add('part %s C19702 10uF' % c)
    add('net LEVEL2_DAC %s.1' % r)
    add('net LEVEL2 %s.2 %s.1' % (r, c))
    add('net GND %s.2' % c)
    add('block LVL2 %s %s' % (r, c))
    # ---- the hold multiplexers: the library's mux block with its enable on the strobe
    for name, dac, sig in (('HMF', 'CV_FREQ', 'CVF'), ('HMQ', 'CV_RES', 'CVQ'), ('HML', 'CV_LEVEL', 'CVL')):
        u, c = R('U'), R('C')
        add('\n# ---- %s: %s onto the eight voices\' hold capacitors, one at a time, while CV_STROBE is low' % (name, dac))
        add('part %s C970231                        # TMUX1308PWR' % u)
        add('part %s C14663 100nF' % c)
        add('net +3V3 %s.16 %s.1' % (u, c))
        add('net GND %s.8 %s.2' % (u, c))
        add('net CV_STROBE %s.6' % u)
        rs = R('R')
        add('part %s %s 220Ω             # the DAC pin kept off the multiplexer and the hold capacitors: a strobe moves a capacitor 13 %% of the way' % (rs, have('0603WAF2200T5E')))
        add('net %s %s.1' % (dac, rs))
        add('net %s_D %s.2 %s.3' % (name, rs, u))
        for pin, a in ((11, 'CV_A0'), (10, 'CV_A1'), (9, 'CV_A2')):
            add('net %s %s.%d' % (a, u, pin))
        for i, pin in enumerate((13, 14, 15, 12, 1, 5, 2, 4)):
            add('net %s%d %s.%d' % (sig, i + 1, u, pin))
        add('block %s %s %s %s' % (name, u, c, rs))
        add('bypass %s %s.16' % (c, u))
    # ---- VRS: where the reset reservoirs rest between pulses
    r, c = R('R'), R('C')
    add('\n# ---- VRS: an RC copy of VREF for the sixteen reservoirs\' low plates, so the VREF follower never sees them')
    add('part %s %s 100Ω' % (r, have('0603WAF1000T5E')))
    add('part %s C19702 10uF' % c)
    add('net VREF %s.1' % r)
    add('net VRS %s.2 %s.1' % (r, c))
    add('net GND %s.2' % c)
    add('block VRS %s %s' % (r, c))
    # ---- the analog supply node
    fb, c = R('FB'), R('C')
    add('\n# ---- +3V3A: VDDA, VREF+ and the two reference dividers behind a ferrite, off the digital rail')
    add('part %s %s kind=passive' % (fb, have('BLM18PG121SN1D')))
    add('part %s C19702 10uF' % c)
    add('net +3V3 %s.1' % fb)
    add('net +3V3A %s.2 %s.1' % (fb, c))
    add('net GND %s.2' % c)
    add('block AVDD %s %s' % (fb, c))
    add('near U1.29 C6.1 %s.1 %s.2' % (c, fb))
    # ---- crystal
    y, c1, c2 = R('Y'), R('C'), R('C')
    add('\n# ---- the crystal: one cent is 0.058 %; the HSI16 the dsp-g474 runs from is good to 1 %')
    add('part %s %s kind=passive    # 16 MHz, +-10 ppm' % (y, have('X322516MLB4SI')))
    add('part %s %s 12pF' % (c1, have('0402CG120J500NT')))
    add('part %s 0402CG120J500NT 12pF' % c2)
    add('net OSC_IN %s.1 %s.1' % (y, c1))
    add('net OSC_OUT %s.3 %s.1' % (y, c2))
    add('net GND %s.2 %s.4 %s.2 %s.2' % (y, y, c1, c2))
    add('block XTAL %s %s %s' % (y, c1, c2))
    add('near U1.5 %s.1 %s.1' % (y, c1))
    add('near %s.3 %s.1' % (y, c2))            # U1.6 is behind the crystal's own ground pad: routed (11/15, the near gate)
    # ---- mixer
    u = R('U')
    add('\n# ---- the mix: odd voices left, even right, each summer 22k over 47k about VREF, into the codec\'s free line inputs')
    add('part %sA TLV9002IDDFR label=TLV9002     # left' % u)
    add('part %sB TLV9002IDDFR                   # right' % u)
    add('part %sC TLV9002IDDFR                   # the package\'s supply pins' % u)
    cb = R('C')
    add('part %s CC0603KRX7R9BB104 100nF' % cb)
    add('net +3V3 %sC.8 %s.1' % (u, cb))
    add('net GND %sC.4 %s.2' % (u, cb))
    add('bypass %s %sC.8' % (cb, u))
    blk = [u + 'A', u + 'B', u + 'C', cb]
    for side, unit, pins, voices, codec in (('L', 'A', (2, 3, 1), (1, 3, 5, 7), 3), ('R', 'B', (6, 5, 7), (2, 4, 6, 8), 6)):
        inm, inp, out = pins
        rf, cf, co = R('R'), R('C'), R('C')
        add('part %s 0603WAF2202T5E 22kΩ             # MIX_%s feedback: 0.47 a voice' % (rf, side))
        add('part %s %s 100pF           # with %s: 72 kHz, takes the reset kick off' % (cf, have('CL10C101JB8NNNC'), rf))
        add('part %s C19702 10uF                   # into the codec' % co)
        ins = []
        for v in voices:
            ri = R('R')
            ins.append(ri)
            add('part %s 0603WAF4702T5E 47kΩ' % ri)
            add('net LP%d %s.1' % (v, ri))
        add('net MIX_%s_SN %s%s.%d %s.1 %s.1 %s' % (side, u, unit, inm, rf, cf, ' '.join(r + '.2' for r in ins)))
        add('net VREF %s%s.%d' % (u, unit, inp))
        add('net MIX_%s %s%s.%d %s.2 %s.2 %s.1' % (side, u, unit, out, rf, cf, co))
        add('net CODEC_%sLIN %s.2 U4.%d' % (side, co, codec))
        blk += [rf, cf, co] + ins
    add('block MIX ' + ' '.join(blk))
    # ---- power: the boost onto the +5V rail, cell sense
    d, rb = R('D'), R('R')
    add('\n# ---- the boost onto the dsp-g474\'s +5V rail behind a Schottky: USB (4.7 V) or a dock (5 V) wins when present')
    add('part %s C8598                          # B5819W' % d)
    add('net VBOOST %s.+' % d)
    add('net +5V %s.-' % d)
    add('part %s 0603WAF1003T5E 100kΩ           # the cell-sense divider\'s foot: half the cell onto an ADC pin' % rb)
    add('net VBAT_SENSE %s.1' % rb)
    add('net GND %s.2' % rb)
    add('block PWR %s %s' % (d, rb))
    # ---- the charger: charger-tp4056's circuit without its cell connector (the cell comes in through block CELL),
    # 280 mA so charger and board together stay under a USB-C sink's 500 mA, 1 uF on VBUS (it carries 10 uF already)
    u, rp, c1, c2, rl, dl = R('U'), R('R'), R('C'), R('C'), R('R'), R('D')
    add('\n# ---- the charger')
    add('part %s C16581                         # TP4056-42-ESOP8' % u)
    add('part %s %s 3.9kΩ          # PROG: about 280 mA' % (rp, have('0603WAF3901T5E')))
    add('part %s CL10A105KB8NNNC 1uF            # VCC in' % c1)
    add('part %s C19702 10uF                    # BAT' % c2)
    add('part %s C21190 1k                      # LED' % rl)
    add('part %s C2286 label=CHG' % dl)
    add('net VBUS %s.VCC %s.CE %s.1 %s.1' % (u, u, c1, rl))
    add('net GND %s.GND %s.EP %s.TEMP %s.2 %s.2 %s.2' % (u, u, u, rp, c1, c2))
    add('net BAT %s.BAT %s.1' % (u, c2))
    add('net CHG_PROG %s.PROG %s.1' % (u, rp))
    add('net CHG_LED_A %s.2 %s.A' % (rl, dl))
    add('net CHG_CHRG %s.CHRG# %s.K' % (u, dl))
    add('block CHG %s %s %s %s %s %s' % (u, rp, c1, c2, rl, dl))
    add('bypass %s %s.VCC' % (c1, u))
    # ---- the MCU's pins for the voices, from the checked map (mcu/pins_dsp.py)
    import pins_dsp, pins
    rows, errs, timers = pins.check()
    assert not errs, errs
    add('\n# ---- the MCU pins the voices take: mcu/pins_dsp.py, checked against the datasheet; the dsp-g474\'s own are above')
    held = set(r[0] for r in pins_dsp.HELD)
    rename = {'LEVEL2': 'LEVEL2_DAC'}
    for name, pin, num, fn, af, st, why in rows:
        if name in held or name in ('BOOST_EN', 'MUTE'):
            continue
        add('net %-12s U1.%-3d                   # %s %s%s' % (rename.get(name, name), num, pin, fn, (': ' + why) if why else ''))
    add('needs GPIO MEAS_A0 MEAS_A1 MEAS_A2')
    s += '\n'.join(L) + '\n'
    # no page lines: sch build draws one sheet ("native pages are not built yet", 11/15)
    open(TXT, 'w').write(s)
    print('wrote docs/rdco.txt: %d part lines' % len(re.findall(r'^part ', s, re.M)))


if __name__ == '__main__':
    main()
