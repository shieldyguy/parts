# 74HC595D,118 — Nexperia 8-bit serial-in shift register with 3-state output latches, SO16

- datasheet: datasheet.pdf — Nexperia 74HC_HCT595, Rev 12, 20 March 2024
- package: SOIC-16 (Nexperia SO16, SOT109-1)
- supply pin: 16 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. HC part: VCC 2.0 to 6.0 V operating. Input and output voltage limits are clamp-current limits: they may be exceeded if IIK/IOK (20 mA) are observed.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1-7,15 | Q1-Q7, Q0 | logic_out | out | 0 to VCC | parallel outputs, 3-state (high-Z while OE# high); bus-driver outputs, IO 35 mA abs max per pin; VOH 3.84 V min at -6 mA (VCC 4.5 V); ICC/IGND 70 mA total caps the sum | Table 2 p.5; Table 4 p.6; Table 6 p.7 |
| 8 | GND | ground | - | 0 V | ground; IGND 70 mA abs max | Table 2 p.5; Table 4 p.6 |
| 9 | Q7S | logic_out | out | 0 to VCC | serial output for cascading, push-pull, not 3-stated; IO 25 mA abs max; VOH 3.84 V min at -4 mA (VCC 4.5 V) | Table 2 p.5; Table 4 p.6; Table 6 p.7 |
| 10 | MR# | logic_in | in | -0.5 to VCC+0.5 | master reset of the shift register, active low; VIH 3.15 V min, VIL 1.35 V max at VCC 4.5 V | Table 2 p.5; Table 4 p.6 |
| 11 | SHCP | logic_in | in | -0.5 to VCC+0.5 | shift register clock, rising edge | Table 2 p.5; Table 4 p.6 |
| 12 | STCP | logic_in | in | -0.5 to VCC+0.5 | storage register clock, rising edge | Table 2 p.5; Table 4 p.6 |
| 13 | OE# | logic_in | in | -0.5 to VCC+0.5 | output enable, active low | Table 2 p.5; Table 4 p.6 |
| 14 | DS | logic_in | in | -0.5 to VCC+0.5 | serial data input | Table 2 p.5; Table 4 p.6 |
| 16 | VCC | power_in | in | 7 V abs max; 2.0 to 6.0 V operating | ICC 70 mA abs max; Ptot 500 mW | Table 4 p.6 |
