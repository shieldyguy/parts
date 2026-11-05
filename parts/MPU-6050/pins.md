# MPU-6050 — TDK InvenSense 6-axis gyro + accelerometer, I2C, QFN-24 4 x 4 mm

- datasheet: datasheet.pdf — InvenSense PS-MPU-6000A-00, Revision 3.4, 08/19/2013
- package: QFN-24 (4 x 4 x 0.9 mm)
- supply pin: 13 (VDD), 8 (VLOGIC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. MPU-6050 pinout (§7.1) matches the filed symbol, pins 1-24. Symbol pin 25 (EP) is the exposed die pad: §11.4.2 says it has no electrical connection and should NOT be soldered to the PCB; the filed footprint does carry a pad 25 for it, so its paste and copper want a look before a board uses it. Logic levels of the I2C and digital pins follow VLOGIC, but their abs max is stated against VDD. ESD 2 kV HBM; latch-up ±100 mA.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | CLKIN | logic_in | in | -0.5 to VDD+0.5 | optional external reference clock; tie to GND if unused; VIH 0.7 VLOGIC, VIL 0.3 VLOGIC | §6.9 p.20; §6.4 p.15; §7.1 p.21 |
| 2-5 | NC | nc | - | - | not internally connected, may carry PCB traces | §7.1 p.21 |
| 14-17 | NC | nc | - | - | not internally connected, may carry PCB traces | §7.1 p.21 |
| 6 | AUX_DA | logic_io | io | -0.5 to VDD+0.5 | auxiliary I2C master data, open drain; VIH 0.7 VLOGIC to VLOGIC+0.5; VOL 0.4 V at 1 mA (VLOGIC above 2 V); IOL 1 mA | §6.9 p.20; §6.5 p.16; §7.1 p.21 |
| 7 | AUX_CL | logic_od | out | -0.5 to VLOGIC+0.5 | auxiliary I2C master clock, open drain; not named in the abs max table, so the aux I2C VIH upper bound is taken; VOL 0.4 V at 1 mA; IOL 1 mA | §6.5 p.16; §7.1 p.21 |
| 8 | VLOGIC | power_in | in | -0.5 to VDD+0.5 | digital I/O supply, 1.71 V to VDD operating, must stay at or below VDD at all times; 10 nF bypass | §6.9 p.20; §6.3 p.14; §7.3 p.22 |
| 9 | AD0 | logic_in | in | -0.5 to VDD+0.5 | I2C address LSB (0 = 0x68, 1 = 0x69); VIH 0.7 VLOGIC, VIL 0.3 VLOGIC | §6.9 p.20; §6.4 p.15; §7.1 p.21 |
| 10 | REGOUT | passive | - | -0.5 to 2 V abs max | internal regulator filter cap, 0.1 uF X7R; not a supply for anything else | §6.9 p.20; §7.3 p.22 |
| 11 | FSYNC | logic_in | in | -0.5 to VDD+0.5 | frame sync input; tie to GND if unused; VIH 0.7 VLOGIC, VIL 0.3 VLOGIC | §6.9 p.20; §6.4 p.15; §7.1 p.21 |
| 12 | INT | logic_out | out | 0 to VLOGIC | interrupt, push-pull or open drain by register; VOH 0.9 VLOGIC, VOL 0.1 VLOGIC (1 MOhm load); open drain VOL 0.1 V at 0.3 mA; abs max -0.5 to VDD+0.5 | §6.9 p.20; §6.4 p.15; §7.1 p.21 |
| 13 | VDD | power_in | in | -0.5 to 6 V abs max | supply, 2.375 to 3.46 V operating; 3.9 mA typ gyro+accel+DMP; 0.1 uF bypass | §6.9 p.20; §6.3 p.14; §7.3 p.22 |
| 18 | GND | ground | - | 0 V (reference) | power supply ground | §7.1 p.21 |
| 19,21,22 | RESV | nc | - | - | reserved, do not connect | §7.1 p.21 |
| 20 | CPOUT | passive | - | -0.5 to 30 V abs max | charge pump capacitor, 2.2 nF X7R rated 50 V; pin swings well above VDD, rating holds for VDD 2.5 to 3.6 V | §6.9 p.20; §7.3 p.22 |
| 23 | SCL | logic_in | in | -0.5 to VDD+0.5 | primary I2C clock (slave); VIH 0.7 VLOGIC to VLOGIC+0.5, VIL -0.5 to 0.3 VLOGIC; 400 kHz max | §6.9 p.20; §6.5 p.16 |
| 24 | SDA | logic_io | io | -0.5 to VDD+0.5 | primary I2C data, open drain; VIH 0.7 VLOGIC to VLOGIC+0.5; VOL 0.4 V at 3 mA; IOL 3 mA at 0.4 V, 5 mA at 0.6 V | §6.9 p.20; §6.5 p.16 |
| 25 | EP | nc | - | - | exposed die pad, no electrical connection; do not solder to the PCB (thermo-mechanical stress) | §11.4.2 p.43 |
