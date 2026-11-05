# SMF5.0CA — HJC 200 W bidirectional TVS, 5 V stand-off, SOD-123FL

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng SMF Series, Rev 2.2 (printed "Rev:2.2")
- package: SOD-123FL
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking HE. JLC's spec table agrees. The filed symbol names pin 1 A and pin 2 K; a CA part has no polarity and no cathode band (Note 1 p.2), so the names carry no meaning.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | A, K | passive | - | -5 to 5 V stand-off | either polarity; VRWM 5 V (IR 800 uA max, doubled for bidirectional at 10 V and under); VBR 6.4-7.0 V at IT 10 mA; VC 9.2 V max at IPP 21.7 A (10/1000 us); PPPM 200 W, PM(AV) 0.4 W | Elec. Char. p.2; Max. Ratings p.1 |
