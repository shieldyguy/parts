# BCP51-16 — 45 V 1 A PNP BJT, SOT-223-4

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-223-4
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. PNP: the datasheet rates every voltage and current negative; limits here are magnitudes. Sheet covers BCP51-BCP53; BCP51 values used. Tab (4) is the collector.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B | analog_in | in | 5 V abs max reverse E-B | base; VEBO -5 V | Max. Ratings p.1; pinout p.1 |
| 2,4 | C | passive | - | 45 V abs max | collector; VCEO -45 V, VCBO -45 V; IC -1 A, PC 1.5 W | Max. Ratings p.1; pinout p.1 |
| 3 | E | passive | - | - | emitter | pinout p.1 |
