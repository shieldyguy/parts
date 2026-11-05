# AT24C256C-SSHL-T — Atmel 256 Kbit I2C serial EEPROM, SOIC-8

- datasheet: datasheet.pdf — Atmel AT24C256C, 8568E-SEEPR, Rev E, 8/2012
- package: SOIC-8, 150 mil (SSHL)
- supply pin: 8 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. VCC 1.7 to 5.5 V operating.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2,3 | A0, A1, A2 | logic_in | in | -1.0 to 7.0 V | device address inputs; internal pulldown when floating, but tie to GND or VCC (pull-up 10 kOhm or less); VIL 0.3 VCC max, VIH 0.7 VCC min | Table 1-1 p.2; Abs. Max. p.2; §4 p.3; Table 5-2 p.4 |
| 4 | GND | ground | - | 0 V | ground | Table 1-1 p.2 |
| 5 | SDA | logic_od | io | 0 to VCC | serial data, open drain, needs external pull-up; VOL 0.4 V max at 2.1 mA (VCC 3.0 V); DC output current 5 mA abs max; survives -1.0 to 7.0 V | Table 1-1 p.2; Abs. Max. p.2; §4 p.3; Table 5-2 p.4 |
| 6 | SCL | logic_in | in | -1.0 to 7.0 V | serial clock input, up to 1 MHz; VIL 0.3 VCC max, VIH 0.7 VCC min | Table 1-1 p.2; Abs. Max. p.2; §4 p.3 |
| 7 | WP | logic_in | in | -1.0 to 7.0 V | write protect: VCC protects the full array, GND allows writes; internal pulldown when floating | Table 1-1 p.2; §4 p.3; Table 4-1 p.3 |
| 8 | VCC | power_in | in | 7.0 V abs max; 1.7 to 5.5 V operating | maximum operating voltage 6.25 V; ICC 3 mA max writing at 5 V | Abs. Max. p.2; Table 5-2 p.4 |
