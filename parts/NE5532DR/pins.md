# NE5532DR — TI dual low-noise audio op amp, SOIC-8

- datasheet: datasheet.pdf — TI SLOS075K, Rev. K, revised December 2025 (NE5532/NE5532A/SA5532/SA5532A)
- package: SOIC-8 (D)
- supply pin: 8 (VCC+)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Rev. K no longer specifies output swing (removed per its revision history); the output row is inferred from the AVD test condition.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT1 | analog_out | out | VCC-+5 to VCC+-5 V | inferred: AVD is tested at VO ±10 V on ±15 V with RL ≥ 600 Ω; no swing spec in Rev. K; IOS 38 mA typ; output short to ground or either supply unlimited (within dissipation) | §5.1 p.3 note 5; §5.5 p.4 |
| 2 | IN1- | analog_in | in | (VCC-) to (VCC+) | inverting; input abs max ±15 V vs supply midpoint and never beyond the supply magnitude; input current ±10 mA abs max; differential input above about 0.6 V draws excess current unless series-limited; VICR ±12 V min at ±15 V | §4 p.2; §5.1 p.3 notes 3-4; §5.5 p.4 |
| 3 | IN1+ | analog_in | in | (VCC-) to (VCC+) | noninverting; same as pin 2 | §4 p.2; §5.1 p.3; §5.5 p.4 |
| 4 | VCC-/GND | power_in | in | -18 V abs max | VCC- (negative supply, 0 V in single-supply use); recommended -5 to -15 V; ratings are vs supply midpoint | §4 p.2; §5.1 p.3; §5.3 p.3 |
| 5 | IN2+ | analog_in | in | (VCC-) to (VCC+) | noninverting, channel 2; same as pin 2 | §4 p.2; §5.1 p.3; §5.5 p.4 |
| 6 | IN2- | analog_in | in | (VCC-) to (VCC+) | inverting, channel 2; same as pin 2 | §4 p.2; §5.1 p.3; §5.5 p.4 |
| 7 | OUT2 | analog_out | out | VCC-+5 to VCC+-5 V | channel 2; same as pin 1 | §4 p.2; §5.1 p.3; §5.5 p.4 |
| 8 | VCC+ | power_in | in | 18 V abs max | positive supply vs midpoint; recommended 5 to 15 V; ICC 6 mA typ / 16 mA max (both channels, ±15 V, no load) | §4 p.2; §5.1 p.3; §5.3 p.3; §5.5 p.4 |
