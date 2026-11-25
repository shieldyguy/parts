#!/usr/bin/env python3
"""Eight voices on one STM32G474RET6 (LQFP64): which pin does what, checked
against the datasheet.

stm32g474_lqfp64.json was extracted from the part's datasheet in the library
(parts/STM32G474RET6/datasheet.pdf, ST DS12288: Table 12 pin definition,
LQFP64 column, and Table 13 alternate functions). This script checks that
every function the design asks of a pin is one that pin has, that no pin is
used twice, and that the eight voices are on eight different timers. It also
writes mcu/pinmap.h for the firmware.

    python3 mcu/pins.py            print the map
    python3 mcu/pins.py --check    exit non-zero on any error
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))

# (name, pin, function, what it is for)
# function is an alternate-function name (Table 13), an "additional function"
# name (Table 12, analog), or GPIO.
PINS = [
    ('RESET1', 'PC0',  'TIM1_CH1',   'voice 1 reset pulse'),
    ('RESET2', 'PC6',  'TIM3_CH1',   'voice 2 reset pulse'),
    ('RESET3', 'PB6',  'TIM4_CH1',   'voice 3 reset pulse'),
    ('RESET4', 'PB2',  'TIM5_CH1',   'voice 4 reset pulse'),
    ('RESET5', 'PA15', 'TIM8_CH1',   'voice 5 reset pulse'),
    ('RESET6', 'PB14', 'TIM15_CH1',  'voice 6 reset pulse'),
    ('RESET7', 'PB4',  'TIM16_CH1',  'voice 7 reset pulse'),
    ('RESET8', 'PB9',  'TIM17_CH1',  'voice 8 reset pulse'),
    ('CV_FREQ',  'PA4',  'DAC1_OUT1',   'frequency control voltages, to multiplexer U20'),
    ('CV_RES',   'PA5',  'DAC1_OUT2',   'resonance control voltages, to multiplexer U21'),
    ('CV_LEVEL', 'PA6',  'DAC2_OUT1',   'lp reset levels, to multiplexer U22'),
    ('LEVEL2',   'PB12', 'OPAMP4_VOUT', 'bp reset level: DAC4 channel 1 through op amp 4 as a follower'),
    ('CV_STROBE', 'PC2', 'TIM20_CH2',   'closes the three multiplexers for 1.5 us of each 5 us slot'),
    ('CV_A0', 'PC10', 'GPIO', 'which voice the three multiplexers are on (DMA writes the port)'),
    ('CV_A1', 'PC11', 'GPIO', ''),
    ('CV_A2', 'PC12', 'GPIO', ''),
    ('MEAS_LP',  'PA1', 'COMP1_INP', 'the measured voice\'s lp, from multiplexer U23'),
    ('MEAS_BP',  'PA7', 'COMP2_INP', 'the measured voice\'s bp, from multiplexer U24'),
    ('MEAS_RST', 'PA0', 'TIM2_ETR',  'the measured voice\'s reset pulse, from multiplexer U25: restarts TIM2'),
    ('MEAS_A0', 'PB10', 'GPIO', 'which voice is being measured'),
    ('MEAS_A1', 'PB13', 'GPIO', ''),
    ('MEAS_A2', 'PB15', 'GPIO', ''),
    ('MIDI_RX', 'PB7',  'USART1_RX', 'MIDI in'),
    ('USB_DM',  'PA11', 'USB_DM',    'USB (MIDI over USB, and the ROM bootloader)'),
    ('USB_DP',  'PA12', 'USB_DP',    ''),
    ('BOOST_EN', 'PC13', 'GPIO',     'AP3012 shutdown pin: analog rails on'),
    ('MUTE',     'PC4',  'GPIO',     'output mute while calibrating'),
    ('VBAT_SENSE', 'PC5', 'ADC2_IN11', 'battery voltage through a divider'),
    ('OSC_IN',  'PF0', 'OSC_IN',  '16 MHz crystal'),
    ('OSC_OUT', 'PF1', 'OSC_OUT', ''),
    ('SWDIO', 'PA13', 'SWDIO-JTMS', 'debug'),
    ('SWCLK', 'PA14', 'SWCLK-JTCK', ''),
]

# Routing inside the chip that the datasheet does not tabulate. Each line was
# read from ST's own HAL headers (STMicroelectronics/stm32g4xx-hal-driver),
# which are not in the parts library; mcu/fetch_headers.sh fetches them and
# the firmware compile check uses them.
INTERNAL = [
    ('DAC3 channel 1 -> COMP1 inverting input (lp threshold)',
     'stm32g4xx_hal_comp.h: COMP_INPUT_MINUS_DAC3_CH1, "for COMP1/3"'),
    ('DAC3 channel 2 -> COMP2 inverting input (bp threshold)',
     'stm32g4xx_hal_comp.h: COMP_INPUT_MINUS_DAC3_CH2, "for COMP2/4"'),
    ('COMP1 output -> TIM2 input 1 (captures 1 and 2)',
     'stm32g4xx_hal_tim_ex.h: TIM_TIM2_TI1_COMP1'),
    ('COMP2 output -> TIM2 input 4 (captures 3 and 4)',
     'stm32g4xx_hal_tim_ex.h: TIM_TIM2_TI4_COMP2'),
    ('DAC4 channel 1 -> OPAMP4 non-inverting input (LEVEL2 follower)',
     'stm32g4xx_hal_opamp.h: OPAMP_NONINVERTINGINPUT_DAC, "DAC4_CH1 for OPAMP4"'),
]


def load():
    with open(os.path.join(HERE, 'stm32g474_lqfp64.json')) as f:
        return json.load(f)


def check():
    ds = load()
    errs, rows, used, timers = [], [], {}, {}
    for name, pin, fn, why in PINS:
        e = ds.get(pin)
        if e is None:
            errs.append('%s: %s is not a pin of the LQFP64 package' % (name, pin))
            continue
        if pin in used:
            errs.append('%s: %s already used by %s' % (name, pin, used[pin]))
        used[pin] = name
        af = None
        if fn == 'GPIO':
            ok = e['type'] == 'I/O'
        elif fn in e.get('additional', []) or any(fn in a.split('/') for a in e.get('additional', [])):
            ok = True
        elif fn in e['name']:
            ok = True                       # the pin's reset function (SWD, OSC)
        else:
            hit = [n for n, v in e.get('af', {}).items() if v == fn]
            ok = bool(hit)
            af = int(hit[0]) if hit else None
        if not ok:
            errs.append('%s: %s has no function %s in the datasheet' % (name, pin, fn))
        m = re.match(r'(TIM\d+)_CH1$', fn)
        if name.startswith('RESET') and m:
            if m.group(1) in timers:
                errs.append('%s shares %s with %s' % (name, m.group(1), timers[m.group(1)]))
            timers[m.group(1)] = name
        rows.append((name, pin, e['lqfp64'], fn, af, e['structure'], why))
    if len(timers) != 8:
        errs.append('expected 8 voice timers, found %d' % len(timers))
    return rows, errs, timers


def main():
    rows, errs, timers = check()
    print('signal      pin   LQFP64  function      AF  I/O    for')
    for name, pin, num, fn, af, st, why in rows:
        print('%-11s %-5s %4d    %-12s %3s  %-5s  %s' % (name, pin, num, fn, '' if af is None else af, st, why))
    print('\ninside the chip (from ST HAL headers, not the datasheet):')
    for what, src in INTERNAL:
        print('  %-62s %s' % (what, src))
    print('\nvoice timers: %s' % ', '.join(sorted(timers, key=lambda s: int(s[3:]))))
    print('also used: TIM2 (32-bit, capture), TIM20 (control-voltage refresh); free: TIM6, TIM7, HRTIM, LPTIM1')
    print('%d of 52 I/O pins used' % len(rows))
    with open(os.path.join(HERE, 'pinmap.h'), 'w') as f:
        f.write('/* Written by pins.py from the checked pin map. Do not edit. */\n')
        f.write('#ifndef PINMAP_H\n#define PINMAP_H\n')
        f.write('/* port index 0=A 1=B 2=C 5=F, pin number, alternate function (0xFF: analog, 0xFE: GPIO out) */\n')
        f.write('typedef struct { unsigned char port, pin, af; } pin_t;\n')
        for name, pin, num, fn, af, st, why in rows:
            mode = af if af is not None else (0xFE if fn == 'GPIO' else 0xFF)
            if name in ('SWDIO', 'SWCLK', 'OSC_IN', 'OSC_OUT', 'USB_DM', 'USB_DP'):
                continue
            f.write('#define PIN_%-10s ((pin_t){%d, %2d, 0x%02X})  /* %s, LQFP64 pin %d: %s */\n' % (
                name, ord(pin[1]) - ord('A'), int(pin[2:]), mode, pin, num, fn))
        f.write('#endif\n')
    for e in errs:
        print('ERROR: ' + e)
    if '--check' in sys.argv:
        print('PASS: every function is on a pin that has it, no pin used twice, eight separate voice timers'
              if not errs else 'FAIL')
        sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
