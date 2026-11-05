# OP07CDR — TI low-offset precision op amp, SOIC-8

- datasheet: datasheet.pdf — TI SLOS099H, Rev. H, revised March 2023 (OP07/OP07C/OP07D)
- package: SOIC-8 (D)
- supply pin: 7 (VCC+)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Datasheet names the supplies V+ and V-; the filed symbol names them VCC+ and VCC- (same pins).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OFFSET N1 | analog_in | in | (VCC-) to (VCC+) | offset null; 20 kΩ pot between pins 1 and 8, wiper to V+; adjust range ±4 mV; no abs max stated for this pin (limit is the supply span); leave open if unused | §5 p.3 (Table 5-1); §6.5 p.5; §8.1 p.8 (Fig. 8-1) |
| 2 | IN- | analog_in | in | (VCC-) to (VCC+) | inverting; single-ended abs max ±22 V but magnitude never above the supply magnitude or 15 V, whichever is less; differential ±30 V abs max; VCM ±13 V min at ±15 V; IB ±1.8 nA typ (OP07C) | §5 p.3; §6.1 p.4 notes 3-4; §6.3 p.4; §6.5 p.5 |
| 3 | IN+ | analog_in | in | (VCC-) to (VCC+) | noninverting; same as pin 2 | §5 p.3; §6.1 p.4; §6.5 p.5 |
| 4 | VCC- | power_in | in | -22 V abs max | V-, negative supply vs midpoint; total VS 44 V abs max single supply; recommended ±3 to ±18 V dual or 6 to 36 V single | §5 p.3; §6.1 p.4; §6.3 p.4 |
| 5 | NC | nc | - | - | do not connect | §5 p.3 (Table 5-1) |
| 6 | OUT | analog_out | out | VCC-+3.5 to VCC+-3.5 V | ±11.5 V min (±12.8 typ) at ±15 V, RL 2 kΩ, 25 °C; ±11 V min over 0-70 °C; ±12 V min at RL 10 kΩ; short to ground or V- continuous, fast short to V+ can destroy it | §6.1 p.4 note 5; §6.5 p.6 |
| 7 | VCC+ | power_in | in | 22 V abs max | V+, positive supply vs midpoint; PD 80 mW typ / 150 mW max no load at ±15 V | §5 p.3; §6.1 p.4; §6.3 p.4; §6.5 p.6 |
| 8 | OFFSET N2 | analog_in | in | (VCC-) to (VCC+) | offset null, other end of the 20 kΩ pot; same as pin 1 | §5 p.3; §8.1 p.8 |
