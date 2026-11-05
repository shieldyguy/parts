# H3V3HT2B — HJC two-line bidirectional 3.3 V ESD clamp, SOT-23

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) H3V3HT2B, Rev 2.0
- package: SOT-23
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking 3B2. JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | -3.3 to 3.3 V working | line 1; bidirectional clamp to pin 3; VRWM; VBR 5 to 7 V at 1 mA; VC 15 V max at IPP 25 A; PPP 350 W (8/20 us); CJ 100 pF max; IR 1 uA max | Function Diagram p.1; Max. Ratings p.1; Electrical Characteristics p.2 |
| 2 | 2 | passive | - | -3.3 to 3.3 V working | line 2; same as pin 1 | Function Diagram p.1 |
| 3 | 3 | passive | - | - | common of both clamps, to GND | Function Diagram p.1 |
