# CP2102-GMR — Silicon Labs USB 2.0 full-speed to UART bridge, internal 3.3 V regulator

- datasheet: datasheet.pdf — Silicon Labs CP2102/9, Rev 1.7, 7/16
- package: WQFN-28 (QFN-28 5x5 mm, center pad GND)
- supply pin: 6 (VDD)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | DCD | logic_in | in | -0.3 to 5.8 | Data Carrier Detect, active low; VIH 2.0 V / VIL 0.8 V; leakage 50 uA max; may be left open | §4 Table 9 p.10; §3 Table 2 p.5; Table 4 p.7 |
| 2 | RI | logic_in | in | -0.3 to 5.8 | Ring Indicator, active low; as pin 1 | §4 Table 9 p.10; Table 2 p.5; Table 4 p.7 |
| 3 | GND | ground | - | 0 V (reference) | ground; VDD+GND total 500 mA max | §4 Table 9 p.10; Table 2 p.5 |
| 4 | D+ | logic_io | io | -0.3 to 5.8 | USB D+; driver VOH 2.8 V min, VOL 0.8 V max; 1.5 k pull-up internal (full speed); VCM 0.8 to 2.5 V; abs max is the any-I/O rating | §4 Table 9 p.10; Table 2 p.5; Table 7 p.8 |
| 5 | D- | logic_io | io | -0.3 to 5.8 | USB D-; as pin 4 | §4 Table 9 p.10; Table 2 p.5; Table 7 p.8 |
| 6 | VDD | power_out | out | 3.0 to 3.6 | 3.3 V regulator output when REGIN is fed (100 mA max, includes the chip); or 3.0-3.6 V supply input with REGIN tied to it; abs max -0.3 to 4.2 V | §4 Table 9 p.10; Table 2 p.5; Table 6 p.8 |
| 7 | REGIN | power_in | in | -0.3 to 5.8 | 5 V regulator input, 4.0 to 5.25 V operating; IREGIN 26 mA max normal, 100 uA suspended; abs max not printed for REGIN, the any-I/O/VBUS figure taken | §4 Table 9 p.10; Table 2 p.5; Table 3 p.6; Table 6 p.8 |
| 8 | VBUS | logic_in | in | -0.3 to 5.8 | VBUS sense; detect threshold 1.0-2.9 V | §4 Table 9 p.10; Table 2 p.5; Table 6 p.8 |
| 9 | RST# | logic_od | io | -0.3 to 5.8 | reset; open-drain output of POR/VDD monitor, drive low 15 us min to reset; VIH 0.7 x VDD, VIL 0.25 x VDD; sink 100 mA abs max | §4 Table 9 p.10; Table 2 p.5; Table 5 p.7 |
| 10,13-22 | NC | nc | - | - | leave unconnected or tie to VDD (pin 18 is VPP on the CP2109 only) | §4 Table 9 p.10 |
| 11 | SUSPEND# | logic_out | out | 0 to VDD | driven low in USB suspend; VOH VDD-0.7 at 3 mA, VOL 0.6 V at 8.5 mA | §4 Table 9 p.10; Table 4 p.7 |
| 12 | SUSPEND | logic_out | out | 0 to VDD | driven high in USB suspend; as pin 11 | §4 Table 9 p.10; Table 4 p.7 |
| 23 | CTS | logic_in | in | -0.3 to 5.8 | Clear To Send input, active low; VIH 2.0 V / VIL 0.8 V | §4 Table 9 p.10; Table 2 p.5; Table 4 p.7 |
| 24 | RTS | logic_out | out | 0 to VDD | Ready To Send output, active low; VOH VDD-0.7 at 3 mA, VOL 0.6 V at 8.5 mA; sink 100 mA abs max | §4 Table 9 p.10; Table 2 p.5; Table 4 p.7 |
| 25 | RXD | logic_in | in | -0.3 to 5.8 | UART receive; VIH 2.0 V / VIL 0.8 V; up to 921600 bps | §4 Table 9 p.10; Table 2 p.5; Table 4 p.7 |
| 26 | TXD | logic_out | out | 0 to VDD | UART transmit; VOH VDD-0.7 at 3 mA, VOL 0.6 V at 8.5 mA | §4 Table 9 p.10; Table 4 p.7 |
| 27 | DSR | logic_in | in | -0.3 to 5.8 | Data Set Ready input, active low | §4 Table 9 p.10; Table 2 p.5; Table 4 p.7 |
| 28 | DTR | logic_out | out | 0 to VDD | Data Terminal Ready output, active low; as pin 26 | §4 Table 9 p.10; Table 4 p.7 |
| 29 | EP | ground | - | 0 V (reference) | center pad, GND in the pinout diagram; solder to PCB pad | Fig. 2 p.11; Table 3 note 2 p.6 |
