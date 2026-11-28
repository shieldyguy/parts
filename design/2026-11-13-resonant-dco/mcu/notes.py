#!/usr/bin/env python3
"""The pitch table: what each voice timer is loaded with for every MIDI note.

A voice's pitch is its timer's period, and the period is a whole number of
timer ticks: (PSC+1)*(ARR+1) ticks of the timer clock (170 MHz; 160 MHz with
RDCO_CORE=33, the dsp-g474 compatible board, which writes note_table_dsp.h). Nothing is
dithered and nothing is fractional, so every cycle is the same length and the
wave repeats exactly. This script finds the divisors, prints how far each note
lands from equal temperament, and writes mcu/note_table.h for the firmware.

    python3 mcu/notes.py            print the table and the worst case
    python3 mcu/notes.py --check    exit non-zero if any note misses 1 cent
"""
import math, os, sys

DSP = os.environ.get('RDCO_CORE') == '33'   # the dsp-g474 compatible board: its board layer runs the chip at 160 MHz
F_TIM = 160_000_000 if DSP else 170_000_000   # timer clock, Hz: HSE 16 MHz /1 *20 /2 on the board, /4 *85 /2 in the 11/13 design
A4 = 440.0
XTAL_PPM = 10 + 20           # X322516MLB4SI: +-10 ppm at 25 C, +-20 ppm -40..85 C
AGING_PPM = 5 * 3            # allowance: 5 years at 3 ppm/year (not on the part's sheet)
T_RESET = 1.0e-6             # reset window asked for, s
HERE = os.path.dirname(os.path.abspath(__file__))


def midi_hz(n):
    return A4 * 2.0 ** ((n - 69) / 12.0)


def cents(f, fref):
    return 1200.0 * math.log2(f / fref)


def divisors(f):
    """Smallest prescaler that lets a 16-bit counter hold the period, then the
    nearest whole count. (PSC+1, ARR+1)."""
    ticks = F_TIM / f
    p = max(1, math.ceil(ticks / 65536.0))
    a = round(ticks / p)
    if a > 65536:
        p += 1
        a = round(ticks / p)
    return p, a


def table():
    rows = []
    for n in range(128):
        f = midi_hz(n)
        p, a = divisors(f)
        fa = F_TIM / (p * a)
        w = max(1, round(T_RESET * F_TIM / p))        # reset pulse, ticks of the prescaled clock
        rows.append(dict(note=n, f=f, psc=p - 1, arr=a - 1, ccr=w, f_actual=fa,
                         cents=cents(fa, f), twin=w * p / F_TIM))
    return rows


def main():
    rows = table()
    xtal_c = cents(1 + (XTAL_PPM + AGING_PPM) * 1e-6, 1)
    worst = max(rows, key=lambda r: abs(r['cents']))
    print('note   f_equal Hz     PSC    ARR   CCR   f_timer Hz    cents    twin us  twin/T %')
    for r in rows:
        if r['note'] % 12 in (0, 9) or r['note'] in (127,):
            print('%4d  %11.4f  %6d  %5d  %4d  %11.4f  %+7.4f  %7.3f  %7.4f' % (
                r['note'], r['f'], r['psc'], r['arr'], r['ccr'], r['f_actual'], r['cents'],
                r['twin'] * 1e6, 100 * r['twin'] * r['f_actual']))
    print('(every 12th note and its A shown; all 128 are in note_table.h)')
    print('worst rounding: note %d, %+.4f cents' % (worst['note'], worst['cents']))
    print('crystal: +-%d ppm tolerance and temperature, +-%d ppm aging allowance = +-%.4f cents' % (
        XTAL_PPM, AGING_PPM, xtal_c))
    total = abs(worst['cents']) + xtal_c
    print('worst case, rounding plus crystal: +-%.4f cents (limit 1)' % total)
    print('longest reset window as a share of the period: %.3f %% (note %d)' % (
        max(100 * r['twin'] * r['f_actual'] for r in rows),
        max(rows, key=lambda r: r['twin'] * r['f_actual'])['note']))
    with open(os.path.join(HERE, 'note_table_dsp.h' if DSP else 'note_table.h'), 'w') as f:
        f.write('/* Written by notes.py. Do not edit: change notes.py and rerun it.\n')
        f.write(' * Timer clock %d Hz. period = (psc+1)*(arr+1) ticks, a whole number.\n' % F_TIM)
        f.write(' * ccr = reset pulse width in prescaled ticks. */\n')
        f.write('#ifndef NOTE_TABLE_H\n#define NOTE_TABLE_H\n#include <stdint.h>\n')
        f.write('#define F_TIM_HZ %dUL\n' % F_TIM)
        f.write('typedef struct { uint16_t psc; uint16_t arr; uint16_t ccr; } note_div_t;\n')
        f.write('static const note_div_t note_div[128] = {\n')
        for r in rows:
            f.write('    {%5d, %5d, %3d},  /* %3d  %10.4f Hz  %+.4f cents */\n' % (
                r['psc'], r['arr'], r['ccr'], r['note'], r['f'], r['cents']))
        f.write('};\n#endif\n')
    if '--check' in sys.argv:
        bad = [r for r in rows if abs(r['cents']) + xtal_c >= 1.0]
        print('PASS: all 128 notes within 1 cent' if not bad else 'FAIL: %d notes' % len(bad))
        sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
