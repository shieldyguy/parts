# MSB30M — HJC 1000 V 3 A bridge rectifier, UMSB

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) MSB30A thru MSB30M, Rev 1.1
- package: UMSB (4-pin SMD)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Function diagram marks -, + and ~ but no pin numbers; numbers are the filed symbol's. JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | - | passive | - | - | DC - | Function Diagram p.1 |
| 2 | + | passive | - | 1000 V abs max reverse | DC +; VRRM 1000 V per leg, + to -; IF(AV) 3 A, IFSM 100 A, I2t 42 A2s, Tj -55 to 150 C | Max. Ratings p.1 |
| 3 | ~ | passive | - | - | AC input; VRMS 700 V max | Function Diagram p.1; Max. Ratings p.1 |
| 4 | ~ | passive | - | - | AC input; VRMS 700 V max | Function Diagram p.1; Max. Ratings p.1 |
