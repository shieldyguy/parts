# OT2EL4C4JI-111OLP-12.288M — YXC 12.288 MHz CMOS crystal oscillator, 1.8-3.3 V, tri-state enable, SMD3225-4P

- datasheet: datasheet.pdf — YXC YSO110TR "Wide Voltage" family sheet, 3 pp. (LCSC's copy, C5203546)
- package: SMD3225-4P, 3.2 x 2.5 x 1.2 mm max (p.3); filed footprint OSC-SMD_4P-L3.2-W2.5-BL
- supply pin: 4 (VDD)
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against pp.1-3.

Sources: "p.1" = Specifications and Current Consumption; "p.2" = Pin Assignments; "p.3" =
3.2 x 2.5 dimensions, land pattern and note.

For the NAU88C22 MCLK: 12.288 MHz = 256 x 48 kHz. The sheet holds up: VDD 1.8 to 3.3 V, CMOS
output (VOH 90% VDD min, VOL 10% VDD max, 15 pF load, 45-55% duty, 4 ns rise/fall, 3 ms
start-up), and the enable is stated: pin 1 high or floating = output on, low (below 30% VDD) =
output disabled, high-impedance (tri-state). 5 mA max at 3.3 V for 1-40 MHz in 3225.

Odd in the sheet: it is the YSO110TR family sheet and does not decode this MPN; the +-10 ppm
and +-20 ppm grades are the ones JLC lists for it. 3.3 V is the top of the operating range and
no absolute maximum is given, so run it from a 3.3 V rail, never 5 V. The land pattern on p.3
(1.3 x 1.2 mm pads, 2.1 x 1.9 mm centres) is a little tighter than EasyEDA's filed pads
(1.4 x 1.2 at 2.2 x 1.76); both solder. The sheet requires 0.01-0.1 uF from VDD to GND (p.3
note), which the library has at 50 V.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | Tri-state | logic_in | in | 0 to VDD | enable: high (70% VDD min) or floating = on; low (30% VDD max) or GND = output disabled, high-Z | p.1; p.2 |
| 2 | GND | ground | - | 0 V | | p.2 |
| 3 | OUT | logic_out | out | 0 to VDD | CMOS, VOH 90% VDD min, VOL 10% VDD max into 15 pF; 45-55% duty; tr/tf 4 ns max; jitter 0.7 ps (12 kHz-20 MHz) | p.1; p.2 |
| 4 | VDD | power_in | in | 1.8 to 3.3 V | operating range (no abs max stated); 5 mA max at 3.3 V; 0.01-0.1 uF to GND required | p.1; p.2; p.3 |
