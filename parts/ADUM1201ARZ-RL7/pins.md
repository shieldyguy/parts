# ADUM1201ARZ-RL7 — Analog Devices dual-channel digital isolator, 1 forward / 1 reverse, SOIC-8

- datasheet: datasheet.pdf — Analog Devices ADuM1200/ADuM1201, Rev B, 2004
- package: SOIC-8 (R, narrow body)
- supply pin: 1 (VDD1), 8 (VDD2)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. ADuM1201 pinout (Figure 5, Table 13) matches the filed symbol. Each side is referenced to its own ground (GND1 for pins 1-3, GND2 for pins 6-8); channel A runs side 2 to side 1, channel B side 1 to side 2. Average output current 35 mA per pin abs max. Isolation 2500 V rms for 1 min (UL 1577).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VDD1 | power_in | in | -0.5 to 7.0 V abs max | side 1 supply, 2.7 to 5.5 V operating, w.r.t. GND1 | Table 9 p.12; Table 13 p.13 |
| 2 | VOA | logic_out | out | 0 to VDD1 | channel A output, side 1, push-pull CMOS; abs max -0.5 to VDD1+0.5; VOH VDD1-0.5 V min at -4 mA, VOL 0.4 V max at 4 mA (5 V); high when VDD2 is unpowered, indeterminate when VDD1 is | Table 9 p.12; Table 1 p.3; Table 11 p.12 |
| 3 | VIB | logic_in | in | -0.5 to VDD1+0.5 | channel B input, side 1; VIH 0.7 VDD1, VIL 0.3 VDD1; input current 10 uA max | Table 9 p.12; Table 1 p.3 |
| 4 | GND1 | ground | - | 0 V (reference) | side 1 ground | Table 13 p.13 |
| 5 | GND2 | ground | - | 0 V (reference) | side 2 ground, isolated from GND1 | Table 13 p.13 |
| 6 | VOB | logic_out | out | 0 to VDD2 | channel B output, side 2, push-pull CMOS; abs max -0.5 to VDD2+0.5; VOH VDD2-0.5 V min at -4 mA, VOL 0.4 V max at 4 mA (5 V); high when VDD1 is unpowered | Table 9 p.12; Table 1 p.3; Table 11 p.12 |
| 7 | VIA | logic_in | in | -0.5 to VDD2+0.5 | channel A input, side 2; VIH 0.7 VDD2, VIL 0.3 VDD2; input current 10 uA max | Table 9 p.12; Table 1 p.3 |
| 8 | VDD2 | power_in | in | -0.5 to 7.0 V abs max | side 2 supply, 2.7 to 5.5 V operating, w.r.t. GND2 | Table 9 p.12; Table 13 p.13 |
