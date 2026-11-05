# RB751V-40 — HJC 30 V DC (40 V peak) 30 mA small-signal Schottky, SOD-323

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) RB751V-40, Rev 2.0 (ratings block also prints Rev 1.0)
- package: SOD-323
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking 5. JLC lists Vr 40 V; that is the datasheet's VRRM, its DC blocking VDC is 30 V, and the limit here is the 30 V.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 30 V abs max reverse | cathode (band); VDC 30 V (VRRM 40 V repetitive peak only); IF(AV) 30 mA, IFSM 200 mA, PD 200 mW, Tj 125 C | Max. Ratings p.1 |
| 2 | A | passive | - | - | anode | Mechanical Data p.1 (polarity) |
