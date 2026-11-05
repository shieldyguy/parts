# 74HC165D,653 — Nexperia 8-bit parallel-in/serial-out shift register, SO16

- datasheet: datasheet.pdf — Nexperia 74HC_HCT165, Rev 8, 30 May 2024
- package: SOIC-16 (Nexperia SO16, SOT109-1)
- supply pin: 16 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. HC part: VCC 2.0 to 6.0 V operating. Input and output voltage limits are clamp-current limits: they may be exceeded if IIK/IOK (20 mA) are observed.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | PL# | logic_in | in | -0.5 to VCC+0.5 | asynchronous parallel load, active low; VIH 3.15 V min, VIL 1.35 V max at VCC 4.5 V | Table 2 p.3; Table 4 p.5; Table 6 p.6 |
| 2 | CP | logic_in | in | -0.5 to VCC+0.5 | clock, rising edge | Table 2 p.3; Table 4 p.5 |
| 3,4,5,6,11,12,13,14 | D4-D7, D0-D3 | logic_in | in | -0.5 to VCC+0.5 | parallel data inputs (D0 to D7 on 11, 12, 13, 14, 3, 4, 5, 6) | Table 2 p.3; Table 4 p.5 |
| 7 | Q7# | logic_out | out | 0 to VCC | complementary serial output of last stage; push-pull; IO 25 mA abs max; VOH 3.84 V min at -4 mA, VOL 0.33 V max at 4 mA (VCC 4.5 V, -40 to 85 C) | Table 2 p.3; Table 4 p.5; Table 6 p.6 |
| 8 | GND | ground | - | 0 V | ground; IGND 50 mA abs max | Table 2 p.3; Table 4 p.5 |
| 9 | Q7 | logic_out | out | 0 to VCC | serial output of last stage; push-pull; IO 25 mA abs max | Table 2 p.3; Table 4 p.5; Table 6 p.6 |
| 10 | DS | logic_in | in | -0.5 to VCC+0.5 | serial data input | Table 2 p.3; Table 4 p.5 |
| 15 | CE# | logic_in | in | -0.5 to VCC+0.5 | clock enable, active low | Table 2 p.3; Table 4 p.5 |
| 16 | VCC | power_in | in | 7 V abs max; 2.0 to 6.0 V operating | ICC 50 mA abs max; Ptot 500 mW | Table 4 p.5 |
