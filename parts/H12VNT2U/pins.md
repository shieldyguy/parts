# H12VNT2U — HJC two-line unidirectional 12 V ESD clamp, SOT-23

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) H12VNT2U, Rev 2.1
- package: SOT-23
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking AM2. JLC gives CJ 60 pF, the typical; the datasheet max is 90 pF.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 12 V stand-off | line 1, cathode; clamp to pin 3; VRWM; VBR 13.3 to 16 V at 1 mA; VC 27.6 V max at IPP 16 A; PPP 430 W (8/20 us); CJ 90 pF max; IR 1 uA max | Function Diagram p.1; Max. Ratings p.1; Electrical Characteristics p.2 |
| 2 | K | passive | - | 12 V stand-off | line 2, cathode; same as pin 1 | Function Diagram p.1 |
| 3 | A | passive | - | - | common anode, to GND | Function Diagram p.1 |
