# DSK310 — HJC 100 V 3 A Schottky rectifier, SOD-123FL

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) DSK32 thru DSK320, Rev 2.0 (ratings block also prints Rev 1.0)
- package: SOD-123FL
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking K310. JLC agrees; the datasheet's Tj row reads -55 to 125 / -55 to 150 C without saying which columns; JLC's split taken. Filed symbol names its pins 1 and 2, not K and A; by the symbol's bar and the footprint's band, pin 1 is the cathode and pin 2 the anode, as written here.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 100 V abs max reverse | cathode (band); VRRM; IF(AV) 3 A, IFSM 80 A, Tj 150 C; VF 0.85 V max at 3 A | Max. Ratings p.1 |
| 2 | A | passive | - | - | anode | Mechanical Data p.1 (polarity) |
