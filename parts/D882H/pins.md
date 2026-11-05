# D882H — 70 V 3 A NPN BJT, SOT-89-3

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-89-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. JLC lists hFE 320; the sheet gives hFE(1) 160-320.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B | analog_in | in | 6 V abs max reverse E-B | base; VEBO 6 V | Max. Ratings p.1; pinout p.1 |
| 2 | C | passive | - | 70 V abs max | collector; VCEO 70 V, VCBO 70 V; IC 3 A, PC 500 mW | Max. Ratings p.1; pinout p.1 |
| 3 | E | passive | - | - | emitter | pinout p.1 |
