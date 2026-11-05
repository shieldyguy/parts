# SMF12A — HJC 200 W unidirectional TVS, 12 V stand-off, SOD-123FL

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng SMF Series, Rev 2.2 (printed "Rev:2.2")
- package: SOD-123FL
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking BE. JLC's spec table agrees. In this filing pin 1 is the anode and pin 2 the cathode (symbol and footprint agree).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A | passive | - | - | anode; IFSM 30 A, VF 3.5 V max at 25 A | Max. Ratings p.1 |
| 2 | K | passive | - | 12 V stand-off | cathode (band); VRWM 12 V (IR 2.5 uA max); VBR 13.3-14.7 V at IT 1 mA; VC 19.9 V max at IPP 10.1 A (10/1000 us); PPPM 200 W, PM(AV) 0.4 W | Elec. Char. p.2; Max. Ratings p.1 |
