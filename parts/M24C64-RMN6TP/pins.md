# M24C64-RMN6TP — ST 64-Kbit I2C serial EEPROM, 1.8 to 5.5 V, 1 MHz

- datasheet: datasheet.pdf — ST M24C64-W/-R/-F/-DF, DocID16891 Rev 33, June 2016
- package: SOIC-8 (SO8N, MN)
- supply pin: 8 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2,3 | E0,E1,E2 (A0,A1,A2) | logic_in | in | -0.5 to 6.5 | chip enable / address bits b1-b3 of the device select; read as 0 when floating; tie to VCC or VSS; operating VIH max VCC+0.6, VIL 0.3 VCC (VCC 2.5 V and up) | §1 Fig. 2 p.7; Table 1 p.6; §2.3 p.9; §7 Table 6 p.24; Table 14 p.27 |
| 4 | VSS | ground | - | 0 V (reference) | ground | Fig. 2 p.7; Table 1 p.6 |
| 5 | SDA | logic_od | io | -0.5 to 6.5 | serial data, open drain, pull-up to VCC; IOL 5 mA abs max; VOL 0.4 V max at 3 mA (VCC 5.5 V); VIH max 6.5 V | Fig. 2 p.7; §2.2 p.9; Table 6 p.24; Table 14 p.27 |
| 6 | SCL | logic_in | in | -0.5 to 6.5 | serial clock, up to 1 MHz; VIL 0.3 VCC, VIH 0.7 VCC (VCC 2.5 V and up) | Fig. 2 p.7; Table 6 p.24; Table 14 p.27 |
| 7 | WC# | logic_in | in | -0.5 to 6.5 | write control, high = write-protect whole array; low or floating = write enabled; operating VIH max VCC+0.6 | Fig. 2 p.7; §2.4 p.9; Table 6 p.24; Table 14 p.27 |
| 8 | VCC | power_in | in | -0.5 to 6.5 | supply; 1.8 to 5.5 V (R grade); standby 3 uA max at 5.5 V | Fig. 2 p.7; Table 6 p.24; §1 p.6; Table 14 p.27 |
