# 74HC08D,653 — Nexperia quad 2-input AND gate, SO14

- datasheet: datasheet.pdf — Nexperia 74HC_HCT08, Rev 7, 16 April 2020
- package: SOIC-14 (Nexperia SO14, SOT108-1)
- supply pin: 14 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. HC part: VCC 2.0 to 6.0 V operating. Input and output voltage limits are clamp-current limits: they may be exceeded if IIK/IOK (20 mA) are observed.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2,4,5,9,10,12,13 | nA, nB | logic_in | in | -0.5 to VCC+0.5 | data inputs; IIK 20 mA abs max beyond the span; VIH 3.15 V min, VIL 1.35 V max at VCC 4.5 V; leakage 1 uA max | Table 2 p.2; Table 4 p.3; Table 6 p.4 |
| 3,6,8,11 | nY | logic_out | out | 0 to VCC | push-pull; IO 25 mA abs max; VOH 3.84 V min at -4 mA, VOL 0.33 V max at 4 mA (VCC 4.5 V, -40 to 85 C) | Table 2 p.2; Table 4 p.3; Table 6 p.4 |
| 7 | GND | ground | - | 0 V | ground; IGND 50 mA abs max | Table 2 p.2; Table 4 p.3 |
| 14 | VCC | power_in | in | 7 V abs max; 2.0 to 6.0 V operating | ICC 50 mA abs max; quiescent 20 uA max at 6 V; Ptot 500 mW | Table 4 p.3; Table 5 p.3 |
