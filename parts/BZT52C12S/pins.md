# BZT52C12S — 12 V 200 mW zener, SOD-323

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng, BZT52C2V0S thru BZT52C75S, Rev 2.2 (LCSC copy)
- package: SOD-323, 2-terminal, marking WH
- supply pin: none (passive)
- extracted: 2026-10-12

The datasheet prints no pin numbers, only the cathode line on the body (p.1 Mechanical Data, Function Diagram).
part.json's filed symbol and footprint give pad 1 = K, pad 2 = A, the banded end on pad 1.
The SOT-23 BZX84C12LT1G it replaces on the Ryco taillight numbers A = 1, K = 3.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 12.7 V max | zener breakdown at IZT = 5 mA: VZ 11.4 min / 12 nom / 12.7 max V at 5 mA; ZZT 25 Ω max at 5 mA, ZZK 150 Ω max at 1 mA; IR 0.1 µA max at VR = 8 V; temp coeff +6.0 to +10.0 mV/°C | Electrical Characteristics p.2 |
| 2 | A | passive | - | - | VF 0.9 V max at IF = 10 mA; PD 200 mW at 25 °C, RθJA 417 °C/W; Tj -55 to +150 °C | Maximum Ratings p.1 |
