# H12VNT2B — HJC two-line bidirectional 12 V ESD clamp, SOT-23

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) H12VNT2B, Rev 2.1
- package: SOT-23
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking AB2. JLC lists IPP 35 A; the datasheet says 19 A, and gives VC only as typical.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | -12 to 12 V working | line 1; bidirectional clamp to pin 3; VRWM; VBR 13.3 to 16.5 V at 1 mA; VC 26 V typ at IPP 19 A; PPP 1260 W (8/20 us); CJ 60 pF max; IR 1 uA max | Function Diagram p.1; Max. Ratings p.1; Electrical Characteristics p.2 |
| 2 | 2 | passive | - | -12 to 12 V working | line 2; same as pin 1 | Function Diagram p.1 |
| 3 | 3 | passive | - | - | common of both clamps, to GND | Function Diagram p.1 |
