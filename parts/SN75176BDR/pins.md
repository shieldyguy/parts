# SN75176BDR — TI differential bus transceiver (RS-485/RS-422), 5 V, SOIC-8

- datasheet: datasheet.pdf — TI SLLS101E, revised January 2014
- package: SOIC-8 (D)
- supply pin: 8 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. SN75176B is the 0 to 70 C grade. VCC 4.75 to 5.25 V operating. Bus voltages are with respect to GND.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | R | logic_out | out | 0 to VCC | receiver output, 3-state (high-Z while RE# high); VOH 2.7 V min at -400 uA, VOL 0.45 V max at 8 mA; open bus inputs give an indeterminate output (no failsafe) | Pinout p.1; Function Tables p.2; Receiver Electrical Characteristics p.6 |
| 2 | RE# | logic_in | in | 5.5 V abs max | receiver enable, active low; VIH 2 V min, VIL 0.8 V max | Pinout p.1; Abs. Max. p.4; Rec. Op. Cond. p.4 |
| 3 | DE | logic_in | in | 5.5 V abs max | driver enable, active high; VIH 2 V min, VIL 0.8 V max | Pinout p.1; Abs. Max. p.4; Rec. Op. Cond. p.4 |
| 4 | D | logic_in | in | 5.5 V abs max | driver input; VIH 2 V min, VIL 0.8 V max; the abs max table names only "enable input voltage", the 5.5 V is taken to cover D as the other TTL input | Pinout p.1; Abs. Max. p.4; Rec. Op. Cond. p.4 |
| 5 | GND | ground | - | 0 V | ground | Pinout p.1 |
| 6 | A | logic_io | io | -10 to 15 V | non-inverting bus terminal; abs max -10 to 15 V, operating -7 to 12 V; driver VOD 1.5 V min into 54 Ohm, IOH/IOL 60 mA; receiver threshold +/-0.2 V, 12 kOhm min input resistance | Pinout p.1; Abs. Max. p.4; Rec. Op. Cond. p.4; Driver Electrical Characteristics p.5; Receiver Electrical Characteristics p.6 |
| 7 | B | logic_io | io | -10 to 15 V | inverting bus terminal; as A | Pinout p.1; Abs. Max. p.4; Rec. Op. Cond. p.4 |
| 8 | VCC | power_in | in | 7 V abs max; 4.75 to 5.25 V operating | supply | Abs. Max. p.4; Rec. Op. Cond. p.4 |
