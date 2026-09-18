# BAV21WS — Hongjiacheng 250 V, 200 mA fast switching diode, SOD-323

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng BAV19WS thru BAV21WS, Rev 2.0 (LCSC copy)
- package: SOD-323, cathode line on the cathode end (p.1 Mechanical Data). part.json (LCSC C7420334) numbers pin 1 A and pin 2 K; the datasheet numbers neither terminal, so pin 2 = cathode rests on the filed symbol and the band.
- supply pin: none
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 2 | K | passive | - | 250 V abs max reverse | VRRM 250 V, VRMS 200 V; V(BR)R 250 V at IR 100 uA; IR 100 nA max at VR = VRMS; CT 5 pF max at 0 V; trr 50 ns max | Maximum Ratings and Electrical Characteristics tables pp.1-2 |
| 1 | A | passive | - | - | IF(AV) 200 mA; IFRM 625 mA; IFSM 2.5 A for 1 us, 0.5 A for 1 s; VF 1.0 V max at 100 mA, 1.25 V max at 200 mA (no low-current maximum given; Fig.1 is typical only); Pd 250 mW, RθJA 500 C/W | Maximum Ratings p.1; Electrical Characteristics p.2 |

Junction and storage -55 to 150 C (Maximum Ratings p.1).
