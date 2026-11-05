# HJ8205 — 20 V 4.3 A dual N-channel MOSFET, common drain, SOT-23-6

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-23-6
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 6 | G1 | analog_in | in | -12 to 12 V abs max | gate 1; VGS ±12 V | Max. Ratings p.1; pinout p.1 |
| 4 | G2 | analog_in | in | -12 to 12 V abs max | gate 2; VGS ±12 V | Max. Ratings p.1; pinout p.1 |
| 2,5 | D1/D2 | passive | - | 20 V abs max | common drain of both FETs; VDS 20 V; ID 4.3 A, IDM 21.5 A, PD 1.25 W | Max. Ratings p.1; pinout p.1 |
| 1 | S1 | passive | - | - | source 1 | pinout p.1 |
| 3 | S2 | passive | - | - | source 2 | pinout p.1 |
