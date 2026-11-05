# BZT52C9V1 — HJC 9.1 V 350 mW zener, SOD-123

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) BZT52C2V0 thru BZT52C75, Rev 2.1
- package: SOD-123
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking WE. JLC lists VZ 8.85 to 9.56 V; the datasheet's minimum is 8.65 V, used here.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 8.65 to 9.56 V reverse (zener) | cathode (band); VZ 8.65/9.1/9.56 V at IZT 5 mA; ZZT 15 Ohm max; IR 0.5 uA max at VR 6.0 V; PD 350 mW, Tj -55 to 150 C | Max. Ratings p.1; Elec. Char. p.2 |
| 2 | A | passive | - | 0.9 V max forward | anode; VF 0.9 V max at IF 10 mA | Max. Ratings p.1 |
