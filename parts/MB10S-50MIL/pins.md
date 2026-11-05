# MB10S — MDD 1000 V 1 A bridge rectifier, MBS

- datasheet: datasheet.pdf — MDD MB1S thru MB10S, Rev 2024A2
- package: MBS (4-pin SMD)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Package drawing numbers (1) +, (2) -, (3)(4) ~, matching the filed symbol. The PDF's per-part voltage columns do not render (font without glyphs); 1000 V comes from the header range "100 to 1000 V" with MB10S its top part, and JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | + | passive | - | 1000 V abs max reverse | DC +; VRRM 1000 V per leg, + to -; IF(AV) 1 A, IFSM 35 A, I2t 5.08 A2s, Tj -55 to 150 C | Max. Ratings p.1 |
| 2 | - | passive | - | - | DC - | Package drawing p.1 |
| 3 | C2 | passive | - | - | AC input; VRMS 700 V max | Package drawing p.1; Max. Ratings p.1 |
| 4 | C1 | passive | - | - | AC input; VRMS 700 V max | Package drawing p.1; Max. Ratings p.1 |
