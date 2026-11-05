# X49SM8MSD2SC — YXC 8 MHz crystal, 20 pF load, HC-49SMD

- datasheet: datasheet.pdf — YXC HC-49SMD crystal unit sheet, one page, no revision or date printed (PDF modified 2025-03-20)
- package: HC-49SMD (11.4 x 4.8 mm, 2 pads)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Frequency, CL and tolerance are this part number's (JLC's spec table); the sheet covers the series. No electrical abs max: the limit that matters is drive level, in Notes. JLC lists ESR 70 Ohm and stability 30 ppm; the sheet's 7-10 MHz ESR row says 60 Ohm max.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OSC1 | passive | - | - | crystal terminal; 8 MHz, CL 20 pF, 20 ppm at 25 C; drive level 500 uW max (100 uW typ); ESR 60 Ohm max; C0 7 pF max | Specifications and ESR tables p.1 |
| 2 | OSC2 | passive | - | - | other crystal terminal | Dimensions p.1 |
