# KBJ410 — HJC 1000 V 4 A bridge rectifier, KBJ

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) KBJ4005 thru KBJ410, Rev 2.0
- package: KBJ (4-pin THT)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Function diagram numbers 1 +, 2 ~, 3 ~, 4 -, matching the filed symbol. JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | + | passive | - | 1000 V abs max reverse | DC +; VRRM 1000 V per leg, + to -; IF(AV) 4 A, IFSM 135 A, I2t 75.63 A2s, Tj -55 to 150 C | Max. Ratings p.1 |
| 2 | AC | passive | - | - | AC input; VRMS 700 V max | Function Diagram p.1; Max. Ratings p.1 |
| 3 | AC | passive | - | - | AC input; VRMS 700 V max | Function Diagram p.1; Max. Ratings p.1 |
| 4 | - | passive | - | - | DC - | Function Diagram p.1 |
