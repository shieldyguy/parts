#!/usr/bin/env python3
"""The pin map for the board that is compatible with dsp-g474: the dsp-g474's
MCU side kept pin for pin (its board layer runs unchanged), and the eight
voices on what is left. Same LQFP-64, same checks as pins.py.

The held pins are from dsp-g474/design/2026-10-06-dsp-g474/docs/dsp-g474.txt.
Five voice signals of the 11/13 map sat on them and moved: voice 8's timer
PB9 -> PA7, the bp comparator PA7 (COMP2) -> PB0 (COMP4), the hold
multiplexers' address PC10-12 -> PA8-10, a measurement address bit PB10 ->
PB11, battery sense PC5 -> PC3. MIDI arrives over the board layer's chain
and USB, so the 11/13 map's USART1 is gone.

    python3 mcu/pins_dsp.py            print the map
    python3 mcu/pins_dsp.py --check    exit non-zero on any error
"""
import sys
import pins

HELD = [
    ('SAI_MCLK', 'PA3',  'SAI1_MCLK_A', 'dsp-g474: codec master clock'),
    ('SAI_SCK',  'PB10', 'SAI1_SCK_A',  'dsp-g474: codec bit clock'),
    ('SAI_FS',   'PB9',  'SAI1_FS_A',   'dsp-g474: codec frame'),
    ('SAI_SDA',  'PC1',  'SAI1_SD_A',   'dsp-g474: to the codec'),
    ('SAI_SDB',  'PB5',  'SAI1_SD_B',   'dsp-g474: from the codec'),
    ('I2C_SCL',  'PC8',  'I2C3_SCL',    'dsp-g474: codec control'),
    ('I2C_SDA',  'PC9',  'I2C3_SDA',    ''),
    ('VCP_TX',   'PC10', 'USART3_TX',   'dsp-g474: console, STDC14 pin 14'),
    ('VCP_RX',   'PC11', 'USART3_RX',   'dsp-g474: console, STDC14 pin 13'),
    ('LINK_TX',  'PC12', 'UART5_TX',    'dsp-g474: the chain, J3 pin 2'),
    ('LINK_RX',  'PD2',  'UART5_RX',    'dsp-g474: the chain, J3 pin 3'),
    ('USB_DM',   'PA11', 'USB_DM',      'dsp-g474: USB'),
    ('USB_DP',   'PA12', 'USB_DP',      ''),
    ('VBUS_SENSE', 'PC5', 'GPIO',       'dsp-g474: raw VBUS through a divider'),
    ('LED_RUN',  'PC7',  'GPIO',        'dsp-g474: RUN LED'),
    ('SWDIO',    'PA13', 'SWDIO-JTMS',  'dsp-g474: debug'),
    ('SWCLK',    'PA14', 'SWCLK-JTCK',  ''),
    ('SWO',      'PB3',  'GPIO',        'dsp-g474: trace out (JTDO-TRACESWO, the pin\'s reset function)'),
    ('BOOT0',    'PB8',  'BOOT0',       'dsp-g474: BOOT button'),
    ('NRST',     'PG10', 'NRST',        'dsp-g474: reset'),
]
VOICES = [
    ('RESET1', 'PC0',  'TIM1_CH1',   'voice 1 reset pulse'),
    ('RESET2', 'PC6',  'TIM3_CH1',   'voice 2 reset pulse'),
    ('RESET3', 'PB6',  'TIM4_CH1',   'voice 3 reset pulse'),
    ('RESET4', 'PB2',  'TIM5_CH1',   'voice 4 reset pulse'),
    ('RESET5', 'PA15', 'TIM8_CH1',   'voice 5 reset pulse'),
    ('RESET6', 'PB14', 'TIM15_CH1',  'voice 6 reset pulse'),
    ('RESET7', 'PB4',  'TIM16_CH1',  'voice 7 reset pulse'),
    ('RESET8', 'PA7',  'TIM17_CH1',  'voice 8 reset pulse (moved off PB9)'),
    ('CV_FREQ',  'PA4',  'DAC1_OUT1',   'frequency control voltages, to a hold multiplexer'),
    ('CV_RES',   'PA5',  'DAC1_OUT2',   'resonance control voltages, to a hold multiplexer'),
    ('CV_LEVEL', 'PA6',  'DAC2_OUT1',   'lp reset levels, to a hold multiplexer'),
    ('LEVEL2',   'PB12', 'OPAMP4_VOUT', 'bp reset level: DAC4 channel 1 through op amp 4 as a follower'),
    ('CV_STROBE', 'PC2', 'TIM20_CH2',   'closes the three hold multiplexers for 1.5 us of each 5 us slot'),
    ('CV_A0', 'PA8',  'GPIO', 'which voice the hold multiplexers are on (DMA writes the port; moved off PC10-12)'),
    ('CV_A1', 'PA9',  'GPIO', ''),
    ('CV_A2', 'PA10', 'GPIO', ''),
    ('MEAS_LP',  'PA1', 'COMP1_INP', 'the measured voice\'s lp, from a multiplexer'),
    ('MEAS_BP',  'PB0', 'COMP4_INP', 'the measured voice\'s bp, from a multiplexer (moved off PA7: COMP4, not COMP2)'),
    ('MEAS_RST', 'PA0', 'TIM2_ETR',  'the measured voice\'s reset pulse, from a multiplexer: restarts TIM2'),
    ('MEAS_A0', 'PB11', 'GPIO', 'which voice is being measured (moved off PB10)'),
    ('MEAS_A1', 'PB13', 'GPIO', ''),
    ('MEAS_A2', 'PB15', 'GPIO', ''),
    ('BOOST_EN', 'PC13', 'GPIO',     'the cell\'s 5 V boost on'),
    ('MUTE',     'PC4',  'GPIO',     'output mute while calibrating'),
    ('VBAT_SENSE', 'PC3', 'ADC12_IN9', 'the cell\'s voltage through a divider (moved off PC5)'),
    ('OSC_IN',  'PF0', 'OSC_IN',  '16 MHz crystal: one cent is 0.058 %, the HSI16 is good to 1 %'),
    ('OSC_OUT', 'PF1', 'OSC_OUT', ''),
]
pins.PINS = HELD + VOICES
pins.INTERNAL = [
    ('DAC3 channel 1 -> COMP1 inverting input (lp threshold)',
     'stm32g4xx_hal_comp.h: COMP_INPUT_MINUS_DAC3_CH1, "for COMP1/3"'),
    ('DAC3 channel 2 -> COMP4 inverting input (bp threshold)',
     'stm32g4xx_hal_comp.h: COMP_INPUT_MINUS_DAC3_CH2, "for COMP2/4"'),
    ('COMP1 output -> TIM2 input 1 (captures 1 and 2)',
     'stm32g4xx_hal_tim_ex.h: TIM_TIM2_TI1_COMP1'),
    ('COMP4 output -> TIM2 input 3 (captures 3 and 4)',
     'stm32g4xx_hal_tim_ex.h: TIM_TIM2_TI3_COMP4'),
    ('DAC4 channel 1 -> OPAMP4 non-inverting input (LEVEL2 follower)',
     'stm32g4xx_hal_opamp.h: OPAMP_NONINVERTINGINPUT_DAC, "DAC4_CH1 for OPAMP4"'),
]

if __name__ == '__main__':
    rows, errs, timers = pins.check()
    print('signal      pin   LQFP64  function      AF  I/O    for')
    for name, pin, num, fn, af, st, why in rows:
        print('%-11s %-5s %4d    %-12s %3s  %-5s  %s' % (name, pin, num, fn, '' if af is None else af, st, why))
    print('\ninside the chip (from ST HAL headers, not the datasheet):')
    for what, src in pins.INTERNAL:
        print('  %-62s %s' % (what, src))
    import re
    free = sorted((p for p in set(pins.load()) - set(r[1] for r in rows) if re.match(r'P[A-G]\d+$', p)),
                  key=lambda p: (p[1], int(p[2:])))
    print('\nvoice timers: %s' % ', '.join(sorted(timers, key=lambda s: int(s[3:]))))
    print('%d of 52 I/O pins used: %d held by dsp-g474, %d by the voices. Free: %s' % (
        len(rows), len(HELD), len(VOICES), ' '.join(free)))
    for e in errs:
        print('ERROR: ' + e)
    if '--check' in sys.argv:
        print('PASS: every function is on a pin that has it, no pin used twice, eight separate voice timers, nothing on a dsp-g474 pin'
              if not errs else 'FAIL')
        sys.exit(1 if errs else 0)
