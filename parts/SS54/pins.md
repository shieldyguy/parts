# SS54 — HJC 40 V 5 A Schottky rectifier, SMA

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng SS52 thru SS520, Rev 2.0 (printed "Rev:2.0")
- package: SMA (DO-214AC)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. JLC's spec table agrees. In this filing pin 1 is the anode and pin 2 the cathode (symbol and footprint agree).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A | passive | - | - | anode | Polarity, Features p.1 |
| 2 | K | passive | - | 40 V abs max reverse | cathode (band); VRRM; IF(AV) 5 A, IFSM 120 A | Max. Ratings p.1 |
