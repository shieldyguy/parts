# FZT955 — 140 V 4 A PNP BJT, SOT-223-3

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-223-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. PNP: the datasheet rates every voltage and current negative; limits here are magnitudes. Tab is the collector; the filed footprint numbers the tab pad 2, matching.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B | analog_in | in | 6 V abs max reverse E-B | base; VEBO -6 V | Max. Ratings p.1; pinout p.1 |
| 2 | C | passive | - | 140 V abs max | collector; VCEO -140 V, VCBO -180 V; IC -4 A, ICM -10 A, PC 3 W (on 52 mm square 2 oz copper) | Max. Ratings p.1; pinout p.1 |
| 3 | E | passive | - | - | emitter | pinout p.1 |
