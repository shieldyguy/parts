# SMBJ15A — HJC 600 W unidirectional TVS, 15 V stand-off, SMB

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng SMBJ Series, Rev 2.1 (printed "Rev:2.1")
- package: SMB (DO-214AA)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking LM. JLC's spec table agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 15 V stand-off | cathode (band); VRWM 15 V (IR 5 uA max); VBR 16.7-18.5 V at IT 1 mA; VC 24.4 V max at IPP 24.59 A (10/1000 us); PPPM 600 W, PM(AV) 5.0 W | Elec. Char. p.2; Max. Ratings p.1 |
| 2 | A | passive | - | - | anode; IFSM 100 A, VF 3.5 V max at 25 A | Max. Ratings p.1 |
