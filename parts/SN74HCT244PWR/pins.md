# SN74HCT244PWR — octal buffer/line driver, 3-state outputs, TTL-compatible inputs (TSSOP-20)

- datasheet: datasheet.pdf — TI SCLS175I, revised February 2025
- package: TSSOP-20 (PW)
- supply pin: 20 (VCC)
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1OE# | logic_in | in | 0 to VCC | active-low output enable for 1A1-1A4/1Y1-1Y4: LOW passes non-inverted data, HIGH forces the 1Y outputs to Hi-Z (§3 Description p.1); VIH ≥2 V, VIL ≤0.8 V at VCC=4.5-5.5 V (§5.3 p.4); no separate abs-max VI row in this revision — excursions beyond 0-VCC are only bounded by the IIK ±20 mA clamp current (§5.1 note 2, p.4) | §4 Table 4-1 p.3; §5.1 p.4; §5.3 p.4 |
| 2 | 1A1 | logic_in | in | 0 to VCC | VIH ≥2 V, VIL ≤0.8 V at VCC=4.5-5.5 V (§5.3 p.4); Ii ≤±100 nA max leakage at VI=VCC or 0, VCC=5.5 V (§5.6 p.6); abs-max excursions beyond 0-VCC bounded by IIK ±20 mA clamp (§5.1 note 2, p.4), not a separate voltage rating | §4 p.3; §5.3 p.4; §5.6 p.6 |
| 3 | 2Y4 | logic_out | out | 0 to VCC, push-pull (3-state) | VOH ≥3.98 V @ IOH=-6 mA, VOL ≤0.26 V @ IOL=6 mA (VCC=4.5 V, worst-case within the 4.5-5.5 V range, §5.6 p.6); light-load VOH ≥4.4 V @ IOH=-20 µA, VOL ≤0.1 V @ IOL=20 µA; Hi-Z when 2OE# is high (§3 p.1); IOZ ≤±0.5 µA max off-state leakage (§5.6 p.6); IO abs max ±35 mA continuous per pin, IOK ±20 mA clamp beyond 0-VCC (§5.1 p.4) | §4 p.3; §5.1 p.4; §5.6 p.6 |
| 4 | 1A2 | logic_in | in | 0 to VCC | same input characteristics as pin 2 (1A1) | §4 p.3; §5.3 p.4; §5.6 p.6 |
| 5 | 2Y3 | logic_out | out | 0 to VCC, push-pull (3-state) | same output characteristics as pin 3 (2Y4); gated by 2OE# (pin 19) | §4 p.3; §5.1 p.4; §5.6 p.6 |
| 6 | 1A3 | logic_in | in | 0 to VCC | same input characteristics as pin 2 (1A1) | §4 p.3; §5.3 p.4; §5.6 p.6 |
| 7 | 2Y2 | logic_out | out | 0 to VCC, push-pull (3-state) | same output characteristics as pin 3 (2Y4); gated by 2OE# (pin 19) | §4 p.3; §5.1 p.4; §5.6 p.6 |
| 8 | 1A4 | logic_in | in | 0 to VCC | same input characteristics as pin 2 (1A1) | §4 p.3; §5.3 p.4; §5.6 p.6 |
| 9 | 2Y1 | logic_out | out | 0 to VCC, push-pull (3-state) | same output characteristics as pin 3 (2Y4); gated by 2OE# (pin 19) | §4 p.3; §5.1 p.4; §5.6 p.6 |
| 10 | GND | ground | -- | 0 V | ground reference | §4 Table 4-1 p.3 |
| 11 | 2A1 | logic_in | in | 0 to VCC | same input characteristics as pin 2 (1A1); gated by 2OE# (pin 19) | §4 p.3; §5.3 p.4; §5.6 p.6 |
| 12 | 1Y4 | logic_out | out | 0 to VCC, push-pull (3-state) | same output characteristics as pin 3 (2Y4); gated by 1OE# (pin 1) | §4 p.3; §5.1 p.4; §5.6 p.6 |
| 13 | 2A2 | logic_in | in | 0 to VCC | same input characteristics as pin 2 (1A1); gated by 2OE# (pin 19) | §4 p.3; §5.3 p.4; §5.6 p.6 |
| 14 | 1Y3 | logic_out | out | 0 to VCC, push-pull (3-state) | same output characteristics as pin 3 (2Y4); gated by 1OE# (pin 1) | §4 p.3; §5.1 p.4; §5.6 p.6 |
| 15 | 2A3 | logic_in | in | 0 to VCC | same input characteristics as pin 2 (1A1); gated by 2OE# (pin 19) | §4 p.3; §5.3 p.4; §5.6 p.6 |
| 16 | 1Y2 | logic_out | out | 0 to VCC, push-pull (3-state) | same output characteristics as pin 3 (2Y4); gated by 1OE# (pin 1) | §4 p.3; §5.1 p.4; §5.6 p.6 |
| 17 | 2A4 | logic_in | in | 0 to VCC | same input characteristics as pin 2 (1A1); gated by 2OE# (pin 19) | §4 p.3; §5.3 p.4; §5.6 p.6 |
| 18 | 1Y1 | logic_out | out | 0 to VCC, push-pull (3-state) | same output characteristics as pin 3 (2Y4); gated by 1OE# (pin 1) | §4 p.3; §5.1 p.4; §5.6 p.6 |
| 19 | 2OE# | logic_in | in | 0 to VCC | active-low output enable for 2A1-2A4/2Y1-2Y4: LOW passes non-inverted data, HIGH forces the 2Y outputs to Hi-Z (§3 Description p.1); VIH ≥2 V, VIL ≤0.8 V at VCC=4.5-5.5 V (§5.3 p.4); abs-max excursions beyond 0-VCC bounded by IIK ±20 mA clamp (§5.1 note 2, p.4) | §4 Table 4-1 p.3; §5.1 p.4; §5.3 p.4 |
| 20 | VCC | power_in | in | -0.5 to 7 V abs max | recommended 4.5 to 5.5 V, nominal 5 V (§5.3 p.4); IIK/IOK ±20 mA clamp current, continuous channel current through VCC or GND ±70 mA total (§5.1 p.4) | §5.1 p.4; §5.3 p.4 |
