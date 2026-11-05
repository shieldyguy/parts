# 1N4148WT — HJC 100 V 150 mA fast switching diode, SOD-523

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) 1N4148WT, Rev 2.0
- package: SOD-523
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking T4. JLC agrees. Filed symbol puts the anode on pin 1 and the cathode on pin 2 (the footprint's band is at pad 2); the datasheet numbers no pins.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A | passive | - | - | anode | Mechanical Data p.1 (polarity) |
| 2 | K | passive | - | 100 V abs max reverse | cathode (band); VRRM; IF(AV) 150 mA, IFRM 300 mA, IFSM 2 A (1 us), Pd 150 mW, Tj -55 to 150 C | Max. Ratings p.1 |
