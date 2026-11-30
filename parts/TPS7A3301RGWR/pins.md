# TPS7A3301RGWR — -36 V, 1 A, low-noise negative LDO, adjustable, VQFN-20 5x5

- datasheet: datasheet.pdf — Texas Instruments SBVS169D, December 2011, revised April 2015
- package: VQFN-20 (RGW) 5x5 mm, 0.65 mm pitch, thermal pad (filed as pad 21, EPAD)
- supply pin: 15 (IN)
- extracted: 2026-11-30

Drafted by Claude from the datasheet, 2026-11-30; Chris to ratify. A negative regulator: IN and
OUT are below GND. VOUT = VREF x (1 + R1/R2), VREF -1.175 V (-1.192 to -1.157 at 25 C), R1 from
OUT to FB, R2 from FB to GND, R2 240k at most. Enable is two-sided: on at +2 V or more (to +10 V)
or at -2 V or below (to VIN); off between -0.4 and +0.4 V. Dropout 290 mV typ at 0.5 A, 325 typ
and 800 max at 1 A; current limit 1.9 A typ; thermal shutdown 170 C; RthJA 33.7 C/W (p.5-6).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT | power_out | out | Abs max -33 V to 0.3 V to GND; OUT to IN -0.3 V to 36 V | output, with pin 20; 10 uF or more to GND for stability, 47 uF recommended | Pin Functions p.4; 6.1 p.5; 6.3 p.5 |
| 2 | NC | nc | - | - | open, or any voltage from GND to IN | Pin Functions p.4 |
| 3 | FB | analog_in | in | Abs max -2 V to 0.3 V to GND | error amplifier input, -1.175 V; 10 nF from FB to OUT recommended; 100 nA max | Pin Functions p.4; 6.1 p.5; 6.5 p.6 |
| 4 | NC | nc | - | - | as pin 2 | Pin Functions p.4 |
| 5 | NC | nc | - | - | as pin 2 | Pin Functions p.4 |
| 6 | NC | nc | - | - | as pin 2 | Pin Functions p.4 |
| 7 | GND | ground | - | 0 V | ground | Pin Functions p.4 |
| 8 | NC | nc | - | - | as pin 2 | Pin Functions p.4 |
| 9 | NC | nc | - | - | as pin 2 | Pin Functions p.4 |
| 10 | NC | nc | - | - | as pin 2 | Pin Functions p.4 |
| 11 | NC | nc | - | - | as pin 2 | Pin Functions p.4 |
| 12 | NC | nc | - | - | as pin 2 | Pin Functions p.4 |
| 13 | EN | logic_in | in | Abs max -36 V to 10 V to GND; recommended VIN to 10 V, magnitude no more than VIN's | on at +2 V or more, or -2 V or below; off within 0.4 V of GND; 1 uA max | Pin Functions p.4; 6.1 p.5; 6.3 p.5; 6.5 p.6 |
| 14 | NR/SS | analog_out | out | Abs max -2 V to 0.3 V to GND | noise reduction and soft-start cap to GND; 1 uF recommended for noise | Pin Functions p.4; 6.1 p.5 |
| 15 | IN | power_in | in | Abs max -36 V to 0.3 V; recommended -35 V to -3 V | input, with pin 16; 10 uF recommended at the pin; UVLO -2 V | Pin Functions p.4; 6.1 p.5; 6.3 p.5 |
| 16 | IN | power_in | in | as pin 15 | input | Pin Functions p.4 |
| 17 | NC | nc | - | - | as pin 2 | Pin Functions p.4 |
| 18 | NC | nc | - | - | as pin 2 | Pin Functions p.4 |
| 19 | NC | nc | - | - | as pin 2 | Pin Functions p.4 |
| 20 | OUT | power_out | out | as pin 1 | output | Pin Functions p.4 |
| 21 | EPAD | ground | - | 0 V | thermal pad, internally GND; to a large ground plane | Pin Functions p.4 |

## Absolute maximum ratings

- IN to GND — -36 V to 0.3 V — 6.1 p.5
- OUT to GND — -33 V to 0.3 V; OUT to IN — -0.3 V to 36 V — 6.1 p.5
- FB, NR/SS to GND — -2 V to 0.3 V; to IN — -0.3 V to 36 V — 6.1 p.5
- EN to GND — -36 V to 10 V — 6.1 p.5
- junction — -40 to 150 C — 6.1 p.5
