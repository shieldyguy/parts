# M24C02-WMN6TP — ST 2 Kbit I2C serial EEPROM, 2.5 to 5.5 V (W range), SO8N

- datasheet: datasheet.pdf — ST M24C01/02-W/-R/-F, DocID024020, Rev 2, September 2013
- package: SO8N, 150 mil (MN)
- supply pin: 8 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. W voltage range, device grade 6 (-40 to 85 C).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2,3 | E0, E1, E2 | logic_in | in | -0.50 to 6.5 V | chip enable (address bits b1 to b3); tie to VCC or VSS; read as 0 when floating | Table 1 p.6; Figure 2 p.6; §2.3 p.7; Table 4 p.19 |
| 4 | VSS | ground | - | 0 V | ground | Figure 2 p.6; §2.5 p.7 |
| 5 | SDA | logic_od | io | 0 to VCC | serial data, open drain out, needs pull-up to VCC; VOL 0.4 V max at 2.1 mA; IOL 5 mA abs max (SDA low); survives -0.50 to 6.5 V; VIH up to VCC+1 | Figure 2 p.6; §2.2 p.7; Table 4 p.19; Table 13 p.22 |
| 6 | SCL | logic_in | in | -0.50 to 6.5 V | serial clock, 400 kHz max (W range); VIL 0.3 VCC max, VIH 0.7 VCC min | Figure 2 p.6; §2.1 p.7; Table 4 p.19; Table 5 p.20; Table 13 p.22 |
| 7 | WC# | logic_in | in | -0.50 to 6.5 V | write control, high disables writes to the whole array; low or floating enables writes | Figure 2 p.6; §2.4 p.7; Table 4 p.19 |
| 8 | VCC | power_in | in | 6.5 V abs max; 2.5 to 5.5 V operating | ICC 1 mA max read, standby 3 uA max at 5.5 V; ESD 3000 V HBM | Table 4 p.19; Table 5 p.20; Table 13 p.22 |
