# FNR4030S2R2MT — cjiang wire-wound shielded power inductor, 2.2 uH, 39 mohm max, Isat 4.9 A

- datasheet: datasheet.pdf — cjiang (Changjiang Microelectronics), Wire Wound SMD Power Inductors, FNR Series
  (19 pages, scanned: no text layer)
- package: SMD 4.0 x 4.0 x 3.0 mm max (FNR4030S, Fig.2 p.2); filed footprint IND-SMD_L4.0-W4.0_FNR40XXS
- supply pin: none (passive)
- extracted: 2026-12-25

Drafted by Claude from the datasheet, 2026-12-25: p.1 (part number code, temperature range), p.2 (dimensions),
p.9 (the FNR4030S table). The table's 2.2 uH row is printed as FNR4030S2R2NT, +-30 % (code N); the part JLC
stocks as C167869 carries code M, +-20 % (p.1), the same coil sorted tighter. The table's notes 3 and 4, which
define the saturation and heat-rating currents, were not read.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | - | 2.2 uH at 100 kHz, 1 V; DCR 39 mohm max, 30 mohm typ; SRF 52 MHz min; saturation current 4.90 A (the table's Max. column), 5.80 A typ; heat-rating current 2.95 A (Max. column), 3.20 A typ; -40 to +125 C including self-heating | p.1; p.9 |
| 2 | 2 | passive | - | - | the other end; not polarised | p.9 |
