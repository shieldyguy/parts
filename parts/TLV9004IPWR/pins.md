# TLV9004IPWR — TI quad 1 MHz RRIO op amp

- datasheet: datasheet.pdf — TI SBOS833R, October 2017, revised November 2021
- package: TSSOP-14 (PW). Table 6-5 p.11-12, the SOIC / SOT-23 (14) / TSSOP column, checked against part.json pin by pin: no disagreement.
- supply pin: 4 (V+)
- extracted: 2026-11-26

Drafted by Claude from the datasheet, 2026-11-26; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT1 | analog_out | out | rail-to-rail; short-circuit ±40 mA typ at VS 5.5 V, continuous to ground for one amplifier per package | output, channel 1 | Table 6-5 p.12; §7.1 p.14; p.17 |
| 2 | IN1- | analog_in | in | (V-)-0.5 V to (V+)+0.5 V abs max; differential (V+)-(V-)+0.2 V; ±10 mA abs max | inverting input, channel 1; diode-clamped to the rails, so a signal more than 0.5 V past a rail is current-limited to 10 mA; IB ±5 pA typ | Table 6-5 p.11; §7.1 p.14; p.17 |
| 3 | IN1+ | analog_in | in | as pin 2 | noninverting input, channel 1 | Table 6-5 p.11; §7.1 p.14 |
| 4 | V+ | power_in | in | (V+)-(V-) 7 V abs max; 1.8 to 5.5 V | 60 µA per amplifier typ, 75 µA max at VS 5.5 V, 25 °C (85 µA max over temperature); Vos ±0.4 mV typ, ±1.6 mV max at VS 5 V, 25 °C (±2 mV max -40 to 125 °C) | Table 6-5 p.12; §7.1 p.14; p.17-18 |
| 5 | IN2+ | analog_in | in | as pin 2 | noninverting input, channel 2 | Table 6-5 p.11; §7.1 p.14 |
| 6 | IN2- | analog_in | in | as pin 2 | inverting input, channel 2 | Table 6-5 p.11; §7.1 p.14 |
| 7 | OUT2 | analog_out | out | as pin 1 | output, channel 2 | Table 6-5 p.12 |
| 8 | OUT3 | analog_out | out | as pin 1 | output, channel 3 | Table 6-5 p.12 |
| 9 | IN3- | analog_in | in | as pin 2 | inverting input, channel 3 | Table 6-5 p.12; §7.1 p.14 |
| 10 | IN3+ | analog_in | in | as pin 2 | noninverting input, channel 3 | Table 6-5 p.12; §7.1 p.14 |
| 11 | V- | power_in | in | (V+)-(V-) 7 V abs max | negative supply; ground in single-supply use | Table 6-5 p.12; §7.1 p.14 |
| 12 | IN4+ | analog_in | in | as pin 2 | noninverting input, channel 4 | Table 6-5 p.12; §7.1 p.14 |
| 13 | IN4- | analog_in | in | as pin 2 | inverting input, channel 4 | Table 6-5 p.12; §7.1 p.14 |
| 14 | OUT4 | analog_out | out | as pin 1 | output, channel 4 | Table 6-5 p.12 |
