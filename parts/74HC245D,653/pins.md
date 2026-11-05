# 74HC245D,653 — Nexperia octal bus transceiver, 3-state, 2.0 to 6.0 V CMOS

- datasheet: datasheet.pdf — Nexperia 74HC_HCT245 product data sheet, Rev 6, 6 September 2021
- package: SOIC-20 (SO20, SOT163-1, D package)
- supply pin: 20 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | DIR | logic_in | in | -0.5 to VCC+0.5 | direction: L = B to A, H = A to B; no VI abs max printed, clamp diodes take IIK ±20 mA beyond -0.5 V / VCC+0.5 V; operate 0 to VCC; II ±1 uA | §5.2 Table 2 p.3; §6 Table 3 p.3; §7 Table 4 p.4; §8 Table 5 p.4 |
| 2-9 | A0-A7 | logic_io | io | -0.5 to VCC+0.5 | 3-state I/O; as output swings 0 to VCC; IIK/IOK ±20 mA clamp beyond -0.5 V / VCC+0.5 V; IO ±35 mA abs max; VOH 3.84 V min / VOL 0.33 V max at 6 mA, VCC 4.5 V (-40 to 85 °C); IOZ ±5 uA | §5.2 Table 2 p.3; §7 Table 4 p.4; §9 Table 6 p.5 |
| 10 | GND | ground | - | 0 V (reference) | IGND -70 mA max | §5.2 Table 2 p.3; §7 Table 4 p.4 |
| 11-18 | B7-B0 | logic_io | io | -0.5 to VCC+0.5 | as pins 2-9 (B7 at 11 down to B0 at 18) | §5.2 Table 2 p.3; §7 Table 4 p.4; §9 Table 6 p.5 |
| 19 | OE# | logic_in | in | -0.5 to VCC+0.5 | output enable, active low; H puts both ports in Z; clamp IIK ±20 mA | §5.2 Table 2 p.3; §6 Table 3 p.3; §7 Table 4 p.4 |
| 20 | VCC | power_in | in | -0.5 to 7 | supply; 2.0 to 6.0 V operating; ICC 70 mA abs max; Ptot 500 mW | §5.2 Table 2 p.3; §7 Table 4 p.4; §8 Table 5 p.4 |
