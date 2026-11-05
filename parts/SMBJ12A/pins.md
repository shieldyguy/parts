# SMBJ12A — HJC 600 W unidirectional TVS, 12 V stand-off, SMB

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng SMBJ Series, Rev 2.1 (printed "Rev:2.1")
- package: SMB (DO-214AA)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Marking LE. JLC's spec table agrees. The filed symbol names its pins 1 and 2; its drawing puts the cathode bar on pin 1.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 12 V stand-off | cathode (band); VRWM 12 V (IR 5 uA max); VBR 13.3-14.7 V at IT 1 mA; VC 19.9 V max at IPP 30.15 A (10/1000 us); PPPM 600 W, PM(AV) 5.0 W | Elec. Char. p.2; Max. Ratings p.1 |
| 2 | 2 | passive | - | - | anode; IFSM 100 A, VF 3.5 V max at 25 A | Max. Ratings p.1 |
