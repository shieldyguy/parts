# H3V3SD3B — HJC bidirectional 3.3 V low-capacitance ESD diode, SOD-323

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) H3V3SD3B, Rev 2.0
- package: SOD-323
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking CC. JLC gives CJ 1 pF, the typical; the datasheet max is 1.5 pF.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | -3.3 to 3.3 V working | either terminal to the line, the other to GND; VRWM; VBR 5 to 8 V at 1 mA; VC 19 V max at IPP 20 A; PPP 380 W (8/20 us); CJ 1.5 pF max; IR 0.5 uA max | Max. Ratings p.1; Electrical Characteristics p.2 |
| 2 | 2 | passive | - | - | other terminal; bidirectional, no polarity | Function Diagram p.1 |
