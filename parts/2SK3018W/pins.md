# 2SK3018W — 30 V 0.1 A N-channel MOSFET, SOT-323-3

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC), Rev 2.0
- package: SOT-323-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. Gate protection diode per the function diagram.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | G | analog_in | in | -20 to 20 V abs max | gate; VGS ±20 V | Max. Ratings p.1; pinout p.1 |
| 3 | D | passive | - | 30 V abs max | drain; VDS 30 V; ID 0.1 A, IDM 0.4 A, PD 200 mW | Max. Ratings p.1; pinout p.1 |
| 2 | S | passive | - | - | source | pinout p.1 |
