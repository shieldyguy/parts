# B772(RANGE:160-320) — 30 V 3 A PNP BJT, SOT-89-3

- datasheet: datasheet.pdf — Jiangsu Changjiang (JCET/CJ) SOT-89-3L sheet, Rev C, December 2013 (printed "C,Dec,2013")
- package: SOT-89-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. PNP: the datasheet rates every voltage and current negative; limits here are magnitudes. hFE rank Y = 160-320 per the suffix.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B | analog_in | in | 6 V abs max reverse E-B | base; VEBO -6 V | Max. Ratings p.1; pinout p.1 |
| 2 | C | passive | - | 30 V abs max | collector; VCEO -30 V, VCBO -40 V; IC -3 A, PC 0.5 W | Max. Ratings p.1; pinout p.1 |
| 3 | E | passive | - | - | emitter | pinout p.1 |
