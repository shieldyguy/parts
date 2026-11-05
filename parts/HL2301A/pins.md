# HL2301A — 20 V 2.3 A P-channel MOSFET, SOT-23-3

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-23-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. P-channel: the datasheet rates VDS and ID negative; limits here are magnitudes. The sheet prints ID -3.5 A at 70 C above -2.3 A at 25 C, which cannot be right; -2.3 A taken.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | G | analog_in | in | -8 to 8 V abs max | gate; VGS ±8 V | Max. Ratings p.1; pinout p.1 |
| 3 | D | passive | - | 20 V abs max | drain; VDS -20 V; ID -2.3 A, IDM -10 A, PD 0.7 W | Max. Ratings p.1; pinout p.1 |
| 2 | S | passive | - | - | source | pinout p.1 |
