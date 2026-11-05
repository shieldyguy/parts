# LBSS84LT1G — 50 V 0.13 A P-channel MOSFET, SOT-23-3

- datasheet: datasheet.pdf — Leshan Radio (LRC), Rev A
- package: SOT-23-3
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pinout matches the filed symbol. P-channel: the datasheet rates VDS and ID negative; limits here are magnitudes.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | G | analog_in | in | -20 to 20 V abs max | gate; VGS ±20 V | Max. Ratings p.1; pinout p.1 |
| 3 | D | passive | - | 50 V abs max | drain; VDS -50 V; ID -0.13 A, IDM -0.52 A, PD 225 mW | Max. Ratings p.1; pinout p.1 |
| 2 | S | passive | - | - | source | pinout p.1 |
