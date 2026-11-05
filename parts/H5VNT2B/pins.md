# H5VNT2B — HJC two-line bidirectional 5 V ESD clamp, SOT-23

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) H5VNT2B, Rev 2.0
- package: SOT-23
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking L5A. Symbol disagreement: the filed symbol names pins 1, 2 K and pin 3 A, but the part is bidirectional (back-to-back clamps, Function Diagram p.1); the names imply a polarity it does not have. Rows follow the datasheet. JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | -5 to 5 V working | line 1; bidirectional clamp to pin 3; VRWM; VBR 5.6 to 8 V at 1 mA; VC 12 V max at IPP 8 A; PPP 95 W (8/20 us); CJ 20 pF max; IR 0.1 uA max | Function Diagram p.1; Max. Ratings p.1; Electrical Characteristics p.2 |
| 2 | K | passive | - | -5 to 5 V working | line 2; same as pin 1 | Function Diagram p.1 |
| 3 | A | passive | - | - | common of both clamps, to GND | Function Diagram p.1 |
