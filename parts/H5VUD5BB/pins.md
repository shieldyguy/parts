# H5VUD5BB — HJC bidirectional 5 V ultra-low-capacitance ESD diode, SOD-523

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) H5VUD5BB, Rev 2.0
- package: SOD-523
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking 5S. JLC gives CJ 0.3 pF, the typical; the datasheet max is 0.5 pF.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | -5 to 5 V working | either terminal to the line, the other to GND; VRWM; VBR 6 to 10 V at 1 mA; VC 25 V max at IPP 5 A; PPP 125 W (8/20 us); CJ 0.5 pF max; IR 0.2 uA max; 15 kV air | Max. Ratings p.1; Electrical Characteristics p.2 |
| 2 | 2 | passive | - | - | other terminal; bidirectional, no polarity | Function Diagram p.1 |
