# L78M05ABDT-TR — ST 5 V 500 mA positive linear regulator, 2 % (A grade), -40 to 125 C (B), DPAK

- datasheet: datasheet.pdf — ST L78M, DS0425, Rev 24, September 2020
- package: DPAK (TO-252)
- supply pin: 1 (IN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. The datasheet's DPAK has INPUT on pin 1, OUTPUT on pin 3 and GND on the tab (the cut middle lead); the filed symbol and footprint number the tab 4, which is the same connection.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | IN | power_in | in | 35 V abs max | VI abs max 35 V for VO 5 to 18 V; dropout 2 V typ, so VI 7 V min for regulation; CI 0.33 uF in the test circuit; RthJA 100 C/W (DPAK) | Figure 2 p.3; Table 1 p.4; Table 2 p.4; Table 4 p.8 |
| 3 | OUT | power_out | out | 4.8 to 5.2 V | 5 V typ, 4.9 to 5.1 V at 25 C; output current internally limited (Isc 300 mA at VI 35 V, peak 700 mA); 500 mA rated; CO 0.1 uF in the test circuit | Figure 2 p.3; Table 1 p.4; Table 4 p.8 |
| 4 | GND | ground | - | 0 V | ground, the DPAK tab; Id 6 mA max | Figure 2 p.3; Table 4 p.8 |
