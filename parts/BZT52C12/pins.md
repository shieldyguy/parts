# BZT52C12 — 12 V 350 mW zener, SOD-123

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng, BZT52C2V0 thru BZT52C75, Rev 2.1 (LCSC copy)
- package: SOD-123, 2-terminal, marking WH
- supply pin: none (passive)
- extracted: 2026-10-12

The datasheet prints no pin numbers, only the cathode band (p.1 Mechanical Data; p.4 outline, "Cathode Band").
part.json's filed symbol and footprint give pad 1 = K, pad 2 = A, the banded end on pad 1.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 12.6 V max | zener breakdown at IZT = 5 mA: VZ 11.40 min / 12 nom / 12.60 max V at 5 mA; ZZT 25 Ω max at 5 mA, ZZK 150 Ω max at 1 mA; IR 0.1 µA max at VR = 8 V; temp coeff +6.0 to +10.0 mV/°C | Electrical Characteristics p.2 |
| 2 | A | passive | - | - | VF 0.9 V max at IF = 10 mA; PD 350 mW at 25 °C, RθJA 357 °C/W; Tj -55 to +150 °C | Maximum Ratings p.1 |
