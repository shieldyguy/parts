# LM393DR2G — onsemi dual low-offset comparator, open-collector, SOIC-8

- datasheet: datasheet.pdf — onsemi LM393/D, Rev. 25, April 2014 (LM393/LM293/LM2903 family)
- package: SOIC-8 (D suffix, case 751)
- supply pin: 8 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Symbol names IN/A/2 (pin 2) and IN/B/2 (pin 6) are the inverting inputs, IN/A (pin 3) and IN/B (pin 5) the noninverting ones, per the datasheet pinout; numbers agree.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT/A | logic_od | out | 0 to 36 V | open collector, needs a pull-up; high level is the pull-up rail, VO abs max 36 V independent of VCC; VOL 400 mV max at 4 mA (700 mV over temp); sink 6 mA min / 16 typ at VO 1.5 V, 20 mA abs max; leakage 1 µA max at 30 V; short to ground continuous, to VCC destructive | p.1 (pin connections); p.2 (Max. Ratings note 2); p.3 (Elec. Char.) |
| 2 | IN/A/2 | analog_in | in | -0.3 to VCC | inverting, comparator A; VICR abs max -0.3 to 36 V, but below 36 V supply the input abs max equals the supply (note 1); VIDR 36 V; VICR 0 to VCC-1.5 V at 25 °C (VCC-2 over temp); IIB 20 nA typ / 250 max | p.1; p.2 (Max. Ratings note 1); p.3 |
| 3 | IN/A | analog_in | in | -0.3 to VCC | noninverting, comparator A; same as pin 2 | p.1; p.2; p.3 |
| 4 | GND | ground | - | 0 V | ground / negative supply | p.1 (pin connections) |
| 5 | IN/B | analog_in | in | -0.3 to VCC | noninverting, comparator B; same as pin 2 | p.1; p.2; p.3 |
| 6 | IN/B/2 | analog_in | in | -0.3 to VCC | inverting, comparator B; same as pin 2 | p.1; p.2; p.3 |
| 7 | OUT/B | logic_od | out | 0 to 36 V | comparator B; same as pin 1 | p.1; p.2; p.3 |
| 8 | VCC | power_in | in | 36 V abs max | or ±18 V split; operates 2 to 36 V; ICC 0.4 mA typ / 1.0 max (both), 2.5 mA max at 30 V | p.1; p.2 (Max. Ratings); p.3 |
