# 2SA1213 — 50 V 2 A PNP BJT, SOT-89-3

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-89-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. PNP: the datasheet rates every voltage and current negative; limits here are magnitudes.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B | analog_in | in | 5 V abs max reverse E-B | base; VEBO -5 V | Max. Ratings p.1; pinout p.1 |
| 2 | C | passive | - | 50 V abs max | collector; VCEO -50 V, VCBO -50 V; IC -2 A, PC 500 mW | Max. Ratings p.1; pinout p.1 |
| 3 | E | passive | - | - | emitter | pinout p.1 |
