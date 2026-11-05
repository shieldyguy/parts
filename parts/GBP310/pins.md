# GBP310 — HJC 1000 V 3 A bridge rectifier, GBP

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) GBP3005 thru GBP310, Rev 2.2
- package: GBP (4-pin THT)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Function diagram numbers 1 +, 2 ~, 3 ~, 4 -, matching the filed symbol. JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | + | passive | - | 1000 V abs max reverse | DC +; VRRM 1000 V per leg, + to -; IF(AV) 3 A, IFSM 90 A, I2t 33.62 A2s, Tj -55 to 150 C | Max. Ratings p.1 |
| 2 | AC | passive | - | - | AC input; VRMS 700 V max | Function Diagram p.1; Max. Ratings p.1 |
| 3 | AC | passive | - | - | AC input; VRMS 700 V max | Function Diagram p.1; Max. Ratings p.1 |
| 4 | - | passive | - | - | DC - | Function Diagram p.1 |
