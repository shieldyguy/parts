# SS8550 — 25 V 1.5 A PNP BJT, SOT-23-3

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-23-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. PNP: the datasheet rates every voltage and current negative; limits here are magnitudes.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B | analog_in | in | 5 V abs max reverse E-B | base; VEBO -5 V | Max. Ratings p.1; pinout p.1 |
| 3 | C | passive | - | 25 V abs max | collector; VCEO -25 V, VCBO -40 V; IC -1.5 A, PC 300 mW | Max. Ratings p.1; pinout p.1 |
| 2 | E | passive | - | - | emitter | pinout p.1 |
