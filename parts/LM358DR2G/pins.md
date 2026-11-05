# LM358DR2G — onsemi dual single-supply op amp, SOIC-8

- datasheet: datasheet.pdf — onsemi LM358/D, Rev. 27, October 2013 (LM258/LM358/LM358A/LM2904 family)
- package: SOIC-8 (D suffix, case 751)
- supply pin: 8 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Datasheet names pin 4 VEE/Gnd; the filed symbol names it GND (same pin).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1OUT | analog_out | out | 0.02 to VCC-1.5 V | VOH 3.3 V min / 3.5 typ at VCC 5 V RL 2 kΩ; 26 V min at VCC 30 V RL 2 kΩ, 27 V at 10 kΩ; VOL 20 mV max at RL 10 kΩ; source 20 mA min, sink 10 mA min; ISC to ground 40 mA typ / 60 max, continuous | p.1 (pin connections); p.3 (Max. Ratings); p.4 (Elec. Char.) |
| 2 | 1IN- | analog_in | in | -0.3 to VCC | inverting; VICR abs max -0.3 to 32 V, but below 32 V supply the input abs max equals the supply (note 2); VIDR ±32 V abs max; IIB -45 nA typ / -250 nA max; VICR 0 to 28.3 V at VCC 30 V | p.1; p.3 (Max. Ratings note 2); p.4 |
| 3 | 1IN+ | analog_in | in | -0.3 to VCC | noninverting; same as pin 2 | p.1; p.3; p.4 |
| 4 | GND | ground | - | 0 V | VEE/Gnd | p.1 (pin connections) |
| 5 | 2IN+ | analog_in | in | -0.3 to VCC | noninverting, channel B; same as pin 2 | p.1; p.3; p.4 |
| 6 | 2IN- | analog_in | in | -0.3 to VCC | inverting, channel B; same as pin 2 | p.1; p.3; p.4 |
| 7 | 2OUT | analog_out | out | 0.02 to VCC-1.5 V | channel B; same as pin 1 | p.1; p.3; p.4 |
| 8 | VCC | power_in | in | 32 V abs max | ±16 V split; operates 3 to 32 V; ICC 0.7 mA typ / 1.2 max at 5 V, 3 mA max at 30 V (both amps) | p.1; p.3 (Max. Ratings); p.4 |
