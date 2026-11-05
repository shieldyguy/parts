# MDD2302 — 20 V 4 A N-channel MOSFET, SOT-23-3

- datasheet: datasheet.pdf — MDD (Microdiode), V1.1
- package: SOT-23-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. JLC gives no type; the sheet titles it "20V N-Channel Enhancement Mode MOSFET".

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | G | analog_in | in | -12 to 12 V abs max | gate; VGS ±12 V | Abs. Max. Ratings p.1; pinout p.1 |
| 3 | D | passive | - | 20 V abs max | drain; VDS 20 V; ID 4 A, IDM 12 A, PD 1.25 W | Abs. Max. Ratings p.1; pinout p.1 |
| 2 | S | passive | - | - | source | pinout p.1 |
