# LM2576SX-5.0/NOPB — TI SIMPLE SWITCHER 5 V 3 A step-down regulator, 52 kHz

- datasheet: datasheet.pdf — TI SNVS107C, June 1999, revised April 2013
- package: TO-263-5 (DDPAK/TO-263 (S), KTT0005B; tab is GND)
- supply pin: 1 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VIN | power_in | in | 45 V abs max | supply; 40 V max operating (LM2576, not HV); IQ 10 mA max; power dissipation internally limited | Connection Diagrams Fig. 36 p.24; Abs. Max. Ratings p.3; Operating Ratings p.3; Elec. Char. p.6 |
| 2 | OUT | power_out | out | -1 to VIN | switch output to the inductor; steady-state abs max -1 V to ground (catch diode clamps); VSAT 1.8 V max at 3 A; current limit 4.2-6.9 A at 25 °C; 52 kHz | Fig. 36 p.24; Abs. Max. Ratings p.3; Elec. Char. p.6 |
| 3 | GND | ground | - | 0 V (reference) | ground | Fig. 36 p.24 |
| 4 | FB | analog_in | in | - | feedback, tie to the regulated 5 V output (internal divider for the 5.0 V version); no abs max printed; VOUT 4.75-5.25 V over 8-40 V and 0.5-3 A | Fig. 36 p.24; Block Diagram p.2; Elec. Char. LM2576-5.0 p.4 |
| 5 | ON#/OFF | logic_in | in | -0.3 to VIN | shutdown, low = on; VIH 2.2 V min (off), VIL 1.0 V max (on) at 25 °C; IIH 30 uA max at 5 V; standby 200 uA max | Fig. 36 p.24; Abs. Max. Ratings p.3; Elec. Char. p.6 |
| 6 | TAB | ground | - | 0 V (reference) | tab is GND | Fig. 36 p.24 |
