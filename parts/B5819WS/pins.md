# B5819WS — HJC 40 V 1 A Schottky, SOD-323

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) B5817WS thru B5819WS, Rev 2.0 (ratings block also prints Rev 1.0)
- package: SOD-323
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking SL. JLC agrees. Filed symbol puts the anode on pin 1 and the cathode on pin 2 (the footprint's band is at pad 2); the datasheet numbers no pins.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A | passive | - | - | anode | Mechanical Data p.1 (polarity) |
| 2 | K | passive | - | 40 V abs max reverse | cathode (band); VRRM; IF(AV) 1 A, IFSM 10 A, Pd 250 mW, Tj -55 to 150 C; VF 0.6 V max at 1 A | Max. Ratings p.1 |
