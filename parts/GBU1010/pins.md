# GBU1010 — HJC 1000 V 10 A bridge rectifier, GBU

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) GBU10005 thru GBU1010, Rev 2.2
- package: GBU (4-pin THT)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Function diagram numbers 1 -, 2 ~, 3 ~, 4 +, matching the filed symbol. JLC lists IFSM 200 A; the datasheet says 175 A.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | - | passive | - | - | DC - | Function Diagram p.1 |
| 2 | ~ | passive | - | - | AC input; VRMS 700 V max | Function Diagram p.1; Max. Ratings p.1 |
| 3 | ~ | passive | - | - | AC input; VRMS 700 V max | Function Diagram p.1; Max. Ratings p.1 |
| 4 | + | passive | - | 1000 V abs max reverse | DC +; VRRM 1000 V per leg, + to -; IF(AV) 10 A, IFSM 175 A, I2t 127 A2s, Tj -55 to 150 C | Max. Ratings p.1 |
