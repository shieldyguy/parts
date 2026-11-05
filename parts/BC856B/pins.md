# BC856B — 65 V 0.1 A PNP BJT, SOT-23-3

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-23-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. PNP: the datasheet rates every voltage and current negative; limits here are magnitudes. Sheet covers BC856-BC858; BC856 values used.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B | analog_in | in | 5 V abs max reverse E-B | base; VEBO -5 V | Max. Ratings p.1; pinout p.1 |
| 3 | C | passive | - | 65 V abs max | collector; VCEO -65 V, VCBO -80 V; IC -0.1 A, PC 200 mW | Max. Ratings p.1; pinout p.1 |
| 2 | E | passive | - | - | emitter | pinout p.1 |
