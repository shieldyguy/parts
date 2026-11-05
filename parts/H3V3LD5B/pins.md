# H3V3LD5B — HJC bidirectional 3.3 V low-capacitance ESD diode, SOD-523

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) H3V3LD5B, Rev 2.1
- package: SOD-523
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking 3C. JLC gives CJ 12.5 pF, the typical; the datasheet max is 25 pF.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | -3.3 to 3.3 V working | either terminal to the line, the other to GND; VRWM; VBR 3.5 to 6.5 V at 1 mA; VC 12 V max at IPP 8 A; PPP 100 W (8/20 us); CJ 25 pF max; IR 0.2 uA max; 25 kV air | Max. Ratings p.1; Electrical Characteristics p.2 |
| 2 | 2 | passive | - | - | other terminal; bidirectional, no polarity | Function Diagram p.1 |
