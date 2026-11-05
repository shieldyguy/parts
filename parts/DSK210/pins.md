# DSK210 — HJC 100 V 2 A Schottky rectifier, SOD-123FL

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) DSK22 thru DSK220, Rev 2.0 (ratings block also prints Rev 1.0)
- package: SOD-123FL
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking K210. JLC agrees; the datasheet's Tj row reads -55 to 125 / -55 to 150 C without saying which columns; JLC's split taken.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 100 V abs max reverse | cathode (band); VRRM; IF(AV) 2 A, IFSM 50 A, Tj 150 C; VF 0.85 V max at 2 A | Max. Ratings p.1 |
| 2 | A | passive | - | - | anode | Mechanical Data p.1 (polarity) |
