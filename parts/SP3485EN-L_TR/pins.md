# SP3485EN-L/TR — Exar (Sipex) 3.3 V half-duplex RS-485/RS-422 transceiver, 10 Mbps, 8-pin NSOIC

- datasheet: datasheet.pdf — Exar SP3485, SP3485_100_061912, Rev 1.0.0, 06/19/12
- package: 8-pin NSOIC (EN, -40 to 85 C)
- supply pin: 8 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. VCC 3.3 V +/-5 % operating; logic inputs tolerate 6.0 V, so 5 V logic can drive DI/DE/RE#.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | RO | logic_out | out | 0 to VCC | receiver output, 3-state (high-Z while RE# high); VOH VCC-0.4 min at -1.5 mA, VOL 0.4 V max at 2.5 mA; abs max -0.3 to 6.0 V; short-circuit 60 mA max | Pin Function p.4; Abs. Max. p.2; Receiver DC Characteristics p.3 |
| 2 | RE# | logic_in | in | -0.3 to 6.0 V | receiver output enable, active low; VIH 2.0 V min, VIL 0.8 V max; 10 uA | Pin Function p.4; Abs. Max. p.2; Driver DC Characteristics p.2 |
| 3 | DE | logic_in | in | -0.3 to 6.0 V | driver output enable, active high; VIH 2.0 V min, VIL 0.8 V max | Pin Function p.4; Abs. Max. p.2; Driver DC Characteristics p.2 |
| 4 | DI | logic_in | in | -0.3 to 6.0 V | driver input; VIH 2.0 V min, VIL 0.8 V max | Pin Function p.4; Abs. Max. p.2; Driver DC Characteristics p.2 |
| 5 | GND | ground | - | 0 V | ground | Pin Function p.4 |
| 6 | A | logic_io | io | -15 to 15 V | non-inverting driver output / receiver input; abs max +/-15 V (receiver input and driver output); differential output 1.5 V min into 27 Ohm; driver short-circuit 250 mA over -7 to 12 V; receiver threshold +/-0.2 V over -7 to 12 V common mode, 12 kOhm min input resistance | Pin Function p.4; Abs. Max. p.2; Driver DC Characteristics p.2; Receiver DC Characteristics p.3 |
| 7 | B | logic_io | io | -15 to 15 V | inverting driver output / receiver input; as A | Pin Function p.4; Abs. Max. p.2 |
| 8 | VCC | power_in | in | 6.0 V abs max; 3.135 to 3.465 V operating | supply 3.3 V +/-5 %; 2 mA max no load; PD 600 mW (NSOIC) | Abs. Max. p.2; Power Requirements p.3 |
