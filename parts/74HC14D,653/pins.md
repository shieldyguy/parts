# 74HC14D,653 — Nexperia hex inverting Schmitt trigger, 2.0 to 6.0 V CMOS

- datasheet: datasheet.pdf — Nexperia 74HC_HCT14 product data sheet, Rev 10, 29 February 2024
- package: SOIC-14 (SO14, SOT108-1, D package)
- supply pin: 14 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,3,5,9,11,13 | 1A-6A | logic_in | in | -0.5 to VCC+0.5 | Schmitt data inputs; no VI abs max printed, clamp diodes take IIK ±20 mA max beyond -0.5 V / VCC+0.5 V (note [1]); operate 0 to VCC; VT+ 1.7-3.15 V, VT- 0.9-2.0 V, VH 0.4 V min at VCC 4.5 V; II ±1 uA max | §6.2 Table 2 p.3; §8 Table 4 p.3; §12 Table 10 p.7 |
| 2,4,6,8,10,12 | 1Y-6Y | logic_out | out | 0 to VCC | push-pull; IO ±25 mA abs max, IOK ±20 mA; VOH 3.84 V min / VOL 0.33 V max at 4 mA, VCC 4.5 V (-40 to 85 °C) | §6.2 Table 2 p.3; §8 Table 4 p.3; §10 Table 6 p.4 |
| 7 | GND | ground | - | 0 V (reference) | IGND -50 mA max | §6.2 Table 2 p.3; §8 Table 4 p.3 |
| 14 | VCC | power_in | in | -0.5 to 7 | supply; 2.0 to 6.0 V operating; ICC 50 mA abs max; Ptot 500 mW | §6.2 Table 2 p.3; §8 Table 4 p.3; §9 Table 5 p.3 |
