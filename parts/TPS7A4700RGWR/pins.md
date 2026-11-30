# TPS7A4700RGWR — 36 V, 1 A, 4 uVrms positive LDO, output set by grounding pins (ANY-OUT), VQFN-20 5x5

- datasheet: datasheet.pdf — Texas Instruments SBVS204G, June 2012, revised May 2026
- package: VQFN-20 (RGW) 5x5 mm, 0.65 mm pitch, thermal pad (filed as pad 21, EP)
- supply pin: 15 (IN)
- extracted: 2026-11-30

Drafted by Claude from the datasheet, 2026-11-30; Chris to ratify. VOUT = 1.4 V plus the sum of
the set pins tied to GND (6.4, 6.4, 3.2, 1.6, 0.8, 0.4, 0.2, 0.1 V), 1.4 to 20.5 V; a set pin
not used floats and takes no voltage but GND. Noise grows with the output: 4.17 uVrms at 1.4 V,
7.25 at 10 V, 12.28 at 15 V (10 Hz to 100 kHz, CNR 1 uF; p.6 and the first typical curve p.7).
Dropout 216 mV typ at 0.5 A, 307 typ and 450 max at 1 A; current limit 1 A min, 1.26 A typ;
thermal shutdown 170 C, reset 150 C; RthJA 32.5 C/W, RthJC(bot) 1.7 C/W (p.5-6).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT | power_out | out | Abs max -0.4 V to 36 V | output, with pin 20; 10 uF or more to GND for stability, 47 uF ceramic recommended | Table 4-1 p.4; 5.1 p.4 |
| 2 | NC | nc | - | - | open, or any voltage from GND to IN | Table 4-1 p.3 |
| 3 | SENSE/FB | analog_in | in | Abs max -0.4 V to 36 V | SENSE on the 4700: must be tied to OUT, at the load | Table 4-1 p.4; 5.1 p.4 |
| 4 | 6P4V2 | analog_in | in | Abs max -0.4 V to 36 V | to GND adds 6.4 V; else floats | Table 4-1 p.3; 5.1 p.4 |
| 5 | 6P4V1 | analog_in | in | Abs max -0.4 V to 36 V | to GND adds 6.4 V; else floats | Table 4-1 p.3; 5.1 p.4 |
| 6 | 3P2V | analog_in | in | Abs max -0.4 V to 36 V | to GND adds 3.2 V; else floats | Table 4-1 p.3; 5.1 p.4 |
| 7 | GND | ground | - | 0 V | ground | Table 4-1 p.3 |
| 8 | 1P6V | analog_in | in | Abs max -0.4 V to 36 V | to GND adds 1.6 V; else floats | Table 4-1 p.3; 5.1 p.4 |
| 9 | 0P8V | analog_in | in | Abs max -0.4 V to 36 V | to GND adds 0.8 V; else floats | Table 4-1 p.3; 5.1 p.4 |
| 10 | 0P4V | analog_in | in | Abs max -0.4 V to 36 V | to GND adds 0.4 V; else floats | Table 4-1 p.3; 5.1 p.4 |
| 11 | 0P2V | analog_in | in | Abs max -0.4 V to 36 V | to GND adds 0.2 V; else floats | Table 4-1 p.3; 5.1 p.4 |
| 12 | 0P1V | analog_in | in | Abs max -0.4 V to 36 V | to GND adds 0.1 V; else floats | Table 4-1 p.3; 5.1 p.4 |
| 13 | EN | logic_in | in | Abs max -0.4 V to 36 V to GND, and no more than 0.4 V above IN; recommended 0 V to VIN | on at 2.0 V or more, off at 0.4 V or less; 2 uA max | Table 4-1 p.3; 5.1 p.4; 5.5 p.6 |
| 14 | NR | analog_out | out | Abs max -0.4 V to 36 V | noise reduction and soft-start cap to GND: 10 nF minimum for stability, 1 uF recommended; sits at VOUT | Table 4-1 p.3; 5.1 p.4; 5.5 p.6 |
| 15 | IN | power_in | in | Abs max -0.4 V to 36 V; recommended 3 V to 35 V | input, with pin 16; 1 uF minimum, 10 uF recommended at the pin; UVLO 2.67 V rising | Table 4-1 p.3; 5.1 p.4; 5.3 p.5 |
| 16 | IN | power_in | in | as pin 15 | input | Table 4-1 p.3 |
| 17 | NC | nc | - | - | open, or any voltage from GND to IN | Table 4-1 p.3 |
| 18 | NC | nc | - | - | as pin 17 | Table 4-1 p.3 |
| 19 | NC | nc | - | - | as pin 17 | Table 4-1 p.3 |
| 20 | OUT | power_out | out | as pin 1 | output | Table 4-1 p.4 |
| 21 | EP | ground | - | 0 V | thermal pad, internally GND; to a large ground plane | Table 4-1 p.4 |

## Absolute maximum ratings

- IN, EN, OUT, NR, SENSE/FB and every set pin to GND — -0.4 V to 36 V — 5.1 p.4
- EN to IN — -36 V to +0.4 V — 5.1 p.4
- junction — -40 to 125 C operating — 5.1 p.4
