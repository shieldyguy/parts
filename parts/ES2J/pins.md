# ES2J — HJC 600 V 2 A fast-recovery rectifier, SMA

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) ES2A thru ES2J, Rev 2.0 (ratings block also prints Rev 1.1)
- package: DO-214AC (SMA)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Filed with pin 1 = A, pin 2 = K (the reverse of its siblings); the footprint puts its silk cathode bar on pad 2, so symbol and footprint agree. JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A | passive | - | - | anode | Mechanical Data p.1 (polarity) |
| 2 | K | passive | - | 600 V abs max reverse | cathode (band); VRRM; IF(AV) 2 A, IFSM 50 A, Tj -55 to 150 C | Max. Ratings p.1 |
