# H24VNT2B — HJC two-line bidirectional 24 V ESD clamp, SOT-23

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) H24VNT2B, Rev 2.0
- package: SOT-23
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking CB2. JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | -24 to 24 V working | line 1; bidirectional clamp to pin 3; VRWM; VBR 26.7 to 30 V at 1 mA; VC 55 V max at IPP 7 A; PPP 385 W (8/20 us); CJ 36 pF max; IR 1 uA max | Function Diagram p.1; Max. Ratings p.1; Electrical Characteristics p.2 |
| 2 | 2 | passive | - | -24 to 24 V working | line 2; same as pin 1 | Function Diagram p.1 |
| 3 | 3 | passive | - | - | common of both clamps, to GND | Function Diagram p.1 |
