# TMUX1308PWR — 5 V bidirectional 8:1 analog multiplexer, 1.8 V logic, fail-safe, injection current control

- datasheet: datasheet.pdf — TI SCDS426E, March 2020, revised October 2022
- package: TSSOP-16 (PW), pinout Table 6-1 p.4
- supply pin: 16 (VDD), 8 (GND)
- extracted: 2026-11-02

Drafted by Claude from the datasheet, 2026-11-02; Chris to ratify.

Pin numbering agrees between symbol and datasheet: part.json gives 1 S4, 2 S6, 3 D, 4 S7,
5 S5, 6 EN#, 7 N.C., 8 GND, 9 A2, 10 A1, 11 A0, 12 S3, 13 S0, 14 S1, 15 S2, 16 VDD, the
same as Table 6-1 (p.4), the 4051 pinout.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 16 | VDD | power_in | in | 6 V abs max; operate 1.62-5.5 V | decouple 0.1 µF to 10 µF to GND, close to the pin | §7.1 p.7; §7.3 p.7; Table 6-1 p.4; §11 p.29 |
| 8 | GND | ground | - | - | IGND 100 mA abs max | Table 6-1 p.4; §7.1 p.7 |
| 6 | EN# | logic_in | in | -0.5 to 6 V abs max, 0-5.5 V operating, independent of VDD (fail-safe) | active low: low = A2:A0 pick one switch, high = all off. VIH 1.25 V min, VIL 0.95 V max at VDD 5 V; leakage ±1 µA. Tie to GND for always-on | Table 6-1 p.4; §7.1 p.7; §7.7 p.10; §9.3.4 p.22; Table 9-1 p.26 |
| 11 | A0 | logic_in | in | -0.5 to 6 V abs max, 0-5.5 V operating, independent of VDD | select bit 0; 1.8 V logic, so a 3.3 V or 5 V GPIO drives it directly; unused select pins to GND or VDD, never floating | §7.7 p.10; §9.3.4 p.22; §9.4 p.26 |
| 10 | A1 | logic_in | in | -0.5 to 6 V abs max, 0-5.5 V operating, independent of VDD | select bit 1 | as A0 |
| 9 | A2 | logic_in | in | -0.5 to 6 V abs max, 0-5.5 V operating, independent of VDD | select bit 2 | as A0 |
| 3 | D | analog_out | inout | -0.5 to VDD+0.5 abs max, 0 to VDD operating | common (drain); 50 mA continuous max (-40 to 85 °C); RON 75 typ/195 max Ω at 5 V (25 °C), 220 Ω max to 85 °C; ΔRON 7 Ω max | §7.1 p.7; §7.3 p.7; §7.6 p.9 |
| 13 | S0 | analog_in | inout | -0.5 to VDD+0.5 abs max, 0 to VDD operating | source 0 (A2:A0 = 000); IS(OFF) ±1 nA typ, ±25 nA max to 85 °C. Beyond the rails the pin is shunted to GND inside; injected current ≤ 50 mA per input, 100 mA total. Unused source inputs to GND | §7.3 p.7; §7.6 p.9; §9.4 p.26 |
| 14 | S1 | analog_in | inout | -0.5 to VDD+0.5 abs max, 0 to VDD operating | source 1 (001) | Table 9-1 p.26 |
| 15 | S2 | analog_in | inout | -0.5 to VDD+0.5 abs max, 0 to VDD operating | source 2 (010) | Table 9-1 p.26 |
| 12 | S3 | analog_in | inout | -0.5 to VDD+0.5 abs max, 0 to VDD operating | source 3 (011) | Table 9-1 p.26 |
| 1 | S4 | analog_in | inout | -0.5 to VDD+0.5 abs max, 0 to VDD operating | source 4 (100) | Table 9-1 p.26 |
| 5 | S5 | analog_in | inout | -0.5 to VDD+0.5 abs max, 0 to VDD operating | source 5 (101) | Table 9-1 p.26 |
| 2 | S6 | analog_in | inout | -0.5 to VDD+0.5 abs max, 0 to VDD operating | source 6 (110) | Table 9-1 p.26 |
| 4 | S7 | analog_in | inout | -0.5 to VDD+0.5 abs max, 0 to VDD operating | source 7 (111) | Table 9-1 p.26 |
| 7 | N.C. | nc | - | - | not connected inside | Table 6-1 p.4 |
