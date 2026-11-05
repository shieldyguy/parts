# H12VSD3B — HJC bidirectional 12 V low-capacitance ESD diode, SOD-323

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) H12VSD3B, Rev 2.0
- package: SOD-323
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking ABLC. JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | -12 to 12 V working | either terminal to the line, the other to GND; VRWM; VBR 13.3 to 16.5 V at 1 mA; VC 32 V max at IPP 20 A; PPP 640 W (8/20 us); CJ 1.5 pF max; IR 1 uA max | Max. Ratings p.1; Electrical Characteristics p.2 |
| 2 | 2 | passive | - | - | other terminal; bidirectional, no polarity | Function Diagram p.1 |
