# TPS61040DBVR — TI low-power 1 MHz PFM boost converter, 1.8 to 6 V in, up to 28 V out, SOT-23-5

- datasheet: datasheet.pdf — TI SLVS413F, October 2002, revised December 2010
- package: SOT-23-5 (DBV)
- supply pin: 5 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | SW | passive | io | 30 V abs max | switch, drain of the internal MOSFET, to inductor and Schottky; ILIM 350-450 mA; RDS(on) 1000 mohm max at VIN 2.4 V; VOUT up to 28 V operating | Table 2 p.3; Abs. Max. Ratings p.4; Rec. Op. Cond. p.4; Elec. Char. p.5 |
| 2 | GND | ground | - | 0 V (reference) | ground | Table 2 p.3 |
| 3 | FB | analog_in | in | -0.3 to VIN+0.3 | feedback to the output divider; reference 1.233 V typ | Table 2 p.3; Operation p.3; Abs. Max. Ratings p.4 |
| 4 | EN | logic_in | in | -0.3 to VIN+0.3 | enable, low = shutdown (output then equals VIN through L and diode); must not float; VIH 1.3 V min, VIL 0.4 V max | Table 2 p.3; Enable p.4; Abs. Max. Ratings p.4; Elec. Char. p.5 |
| 5 | VIN | power_in | in | -0.3 to 7 | supply, 1.8 to 6 V operating; UVLO 1.5 V typ; DBV 357 mW at 25 °C | Table 2 p.3; Abs. Max. Ratings p.4; Dissipation Rating p.4; Rec. Op. Cond. p.4 |
