# H5VUT2U — HJC two-line 5 V ultra-low-capacitance ESD array, SOT-23

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) H5VUT2U, Rev 2.0
- package: SOT-23
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking 5MU. JLC gives CJ 0.6 pF, the typical; the datasheet max is 0.8 pF.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 5 V stand-off | I/O line 1; steering diodes plus a clamp to pin 3; VRWM; VBR 6 to 9 V at 1 mA; VC 16 V max at IPP 5 A (line to pin 3); PPP 80 W (8/20 us); CJ 0.8 pF max to GND; IR 0.2 uA max | Function Diagram p.1; Max. Ratings p.1; Electrical Characteristics p.2 |
| 2 | 2 | passive | - | 5 V stand-off | I/O line 2; same as pin 1; 0.4 pF max between lines | Function Diagram p.1; Electrical Characteristics p.2 |
| 3 | 3 | passive | - | - | common, to GND (the CJ test condition names it GND) | Function Diagram p.1; Electrical Characteristics p.2 |
