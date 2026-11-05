# H5VUD5U — HJC unidirectional 5 V ultra-low-capacitance ESD diode, SOD-523

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) H5VUD5U, Rev 2.0
- package: SOD-523
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking 5U. The function diagram is a steering diode (anode pin 2, cathode pin 1) beside the clamp, matching the filed symbol. JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | C | passive | - | 5 V stand-off | cathode (band), to the protected line; VRWM; VBR 6 to 9 V at 1 mA; VC 15 V max at IPP 5 A; PPP 75 W (8/20 us); CJ 0.8 pF max; IR 0.2 uA max; 25 kV air | Max. Ratings p.1; Electrical Characteristics p.2 |
| 2 | A | passive | - | - | anode, to GND | Function Diagram p.1 |
