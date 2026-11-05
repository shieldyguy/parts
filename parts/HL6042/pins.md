# HL6042 — 20 V 5.0 A P-channel MOSFET, SOT-23-3

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-23-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. P-channel: the datasheet rates VDS and ID negative; limits here are magnitudes.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | G | analog_in | in | -10 to 10 V abs max | gate; VGS ±10 V | Max. Ratings p.1; pinout p.1 |
| 3 | D | passive | - | 20 V abs max | drain; VDS -20 V; ID -5.0 A, IDM -30 A, PD 1.5 W | Max. Ratings p.1; pinout p.1 |
| 2 | S | passive | - | - | source | pinout p.1 |
