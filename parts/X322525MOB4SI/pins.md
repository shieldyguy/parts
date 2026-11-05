# X322525MOB4SI — YXC 25 MHz crystal, 12 pF load, YSX321SL

- datasheet: datasheet.pdf — YXC YSX321SL crystal unit sheet, one page, no revision or date printed (PDF modified 2025-05-08)
- package: SMD 3225, 4 pads (3.2 x 2.5 mm)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Frequency, CL and tolerance are this part number's (JLC's spec table); the sheet covers the series. No electrical abs max: the limit that matters is drive level, in Notes.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OSC1 | passive | - | - | crystal terminal; 25 MHz, CL 12 pF, 10 ppm at 25 C; drive level 200 uW max (100 uW typ); ESR 50 Ohm max; C0 3 pF max | Specifications and ESR tables p.1 |
| 3 | OSC2 | passive | - | - | other crystal terminal | Top View Crystal Connection p.1 |
| 2,4 | GND | ground | - | 0 V | lid pads; to GND | Top View Crystal Connection p.1 |
