# HL3401 — 30 V 4.4 A P-channel MOSFET, SOT-23-3

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-23-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. P-channel: the datasheet rates VDS and ID negative; limits here are magnitudes.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | G | analog_in | in | -12 to 12 V abs max | gate; VGS ±12 V | Max. Ratings p.1; pinout p.1 |
| 3 | D | passive | - | 30 V abs max | drain; VDS -30 V; ID -4.4 A, IDM -17 A, PD 1.2 W | Max. Ratings p.1; pinout p.1 |
| 2 | S | passive | - | - | source | pinout p.1 |
