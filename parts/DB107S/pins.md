# DB107S — MDD 1000 V 1 A bridge rectifier, DBS

- datasheet: datasheet.pdf — MDD DB101S thru DB107S, Rev 2024A4
- package: DBS (4-pin SMD)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Package drawing numbers (1) +, (2) -, (3)(4) ~, matching the filed symbol. VF 1.1 V max per leg at 1 A. JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | + | passive | - | 1000 V abs max reverse | DC +; VRRM 1000 V per leg, + to -; IF(AV) 1 A, IFSM 30 A, Tj -55 to 150 C | Max. Ratings p.1 |
| 2 | - | passive | - | - | DC - | Package drawing p.1 |
| 3 | AC | passive | - | - | AC input; VRMS 700 V max | Package drawing p.1; Max. Ratings p.1 |
| 4 | AC | passive | - | - | AC input; VRMS 700 V max | Package drawing p.1; Max. Ratings p.1 |
