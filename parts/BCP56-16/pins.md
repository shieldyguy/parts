# BCP56-16 — 80 V 1 A NPN BJT, SOT-223-4

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-223-4
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. Sheet covers BCP54-BCP56; BCP56 values used. Tab (4) is the collector.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B | analog_in | in | 5 V abs max reverse E-B | base; VEBO 5 V | Max. Ratings p.1; pinout p.1 |
| 2,4 | C | passive | - | 80 V abs max | collector; VCEO 80 V, VCBO 100 V; IC 1 A, PC 1.33 W | Max. Ratings p.1; pinout p.1 |
| 3 | E | passive | - | - | emitter | pinout p.1 |
