# SP485EEN-L/TR — MaxLinear 5 V half-duplex RS-485/RS-422 transceiver, ±15 kV ESD, 10 Mbps

- datasheet: datasheet.pdf — MaxLinear SP481E / SP485E, REV 1.0.5 (Rev 1.0.5)
- package: SOIC-8 (NSOIC, _N)
- supply pin: 8 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | RO | logic_out | out | 0 to VCC | receiver output, 3-state; abs max -0.3 V to VCC+0.5 V; VOH 3.5 V min at -4 mA, VOL 0.4 V max at 4 mA; short circuit 95 mA max | Pin Functions p.4; Abs. Max. Ratings p.2; Elec. Char. p.3 |
| 2 | RE# | logic_in | in | -0.3 to VCC+0.5 | receiver output enable, active low; VIH 2.0 V / VIL 0.8 V; ±10 uA | Pin Functions p.4; Abs. Max. Ratings p.2; Elec. Char. p.2 |
| 3 | DE | logic_in | in | -0.3 to VCC+0.5 | driver output enable, active high; VIH 2.0 V / VIL 0.8 V | Pin Functions p.4; Abs. Max. Ratings p.2; Elec. Char. p.2 |
| 4 | DI | logic_in | in | -0.3 to VCC+0.5 | driver input; VIH 2.0 V / VIL 0.8 V | Pin Functions p.4; Abs. Max. Ratings p.2; Elec. Char. p.2 |
| 5 | GND | ground | - | 0 V (reference) | ground | Pin Functions p.4 |
| 6 | A | logic_io | io | -15 to 15 | non-inverting driver output / receiver input; driver and receiver abs max ±15 V; common mode -7 to 12 V; differential out 1.5 V min into 27 ohm; receiver threshold ±0.2 V; 12 k min input resistance; driver short circuit ±250 mA; ±15 kV HBM | Pin Functions p.4; Abs. Max. Ratings p.2; Elec. Char. p.2-3 |
| 7 | B | logic_io | io | -15 to 15 | inverting driver output / receiver input; as pin 6 | Pin Functions p.4; Abs. Max. Ratings p.2; Elec. Char. p.2-3 |
| 8 | VCC | power_in | in | 7 V abs max | supply, 4.75 to 5.25 V; 900 uA typ no load | Pin Functions p.4; Abs. Max. Ratings p.2; Elec. Char. p.4 |
