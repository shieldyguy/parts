# GBJ5010 — HJC 1000 V 50 A bridge rectifier, GBJ

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) GBJ50005 thru GBJ5010, Rev 2.1
- package: GBJ (4-pin THT)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Function diagram numbers 1 +, 2 ~, 3 ~, 4 -, matching the filed symbol. 50 A needs a heatsink (RθJ-C 1.5 C/W). JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | + | passive | - | 1000 V abs max reverse | DC +; VRRM 1000 V per leg, + to -; IF(AV) 50 A, IFSM 500 A, I2t 1037.5 A2s, Tj -55 to 150 C | Max. Ratings p.1 |
| 2 | AC | passive | - | - | AC input; VRMS 700 V max | Function Diagram p.1; Max. Ratings p.1 |
| 3 | AC | passive | - | - | AC input; VRMS 700 V max | Function Diagram p.1; Max. Ratings p.1 |
| 4 | - | passive | - | - | DC - | Function Diagram p.1 |
