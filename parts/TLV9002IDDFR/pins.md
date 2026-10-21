# TLV9002IDDFR — TI dual 1 MHz RRIO op amp

- datasheet: datasheet.pdf — TI SBOS833R, revised November 2021
- package: SOT-23-8 (DDF) — same pinout as D, DGK, PW (datasheet Figure 6-6 names DDF with them)
- supply pin: 8 (V+)
- extracted: 2026-09-21

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT1 | analog_out | out | (V-)+20 mV to (V+)-20 mV max at RL 10k, VS 5.5 V (10 mV typ from either rail); 35/55 mV at RL 2k. Short-circuit ±40 mA typ, continuous to ground for one amplifier per package | rail-to-rail output; open-loop output impedance 1200 Ω at 1 MHz; overshoot and phase-margin curves stop at 1 nF load, so a larger capacitance goes behind a series resistor | §7.1 p.14; §7.10 p.17; Fig 7-24 to 7-26 p.22-23 |
| 2 | IN1- | analog_in | in | (V-)-0.5 V to (V+)+0.5 V abs max; differential (V+)-(V-)+0.2 V; ±10 mA abs max | rail-to-rail input, VCM (V-)-0.1 to (V+)+0.1 with no phase reversal; diode-clamped to the rails; IB ±5 pA typ | §7.1 p.14; §7.10 p.17 |
| 3 | IN1+ | analog_in | in | as pin 2 | as pin 2 | §7.1 p.14; §7.10 p.17 |
| 4 | V- | power_in | in | (V+)-(V-) 7 V abs max | ground in single-supply use | §7.1 p.14 |
| 5 | IN2+ | analog_in | in | as pin 2 | as pin 2 | §7.1 p.14; §7.10 p.17 |
| 6 | IN2- | analog_in | in | as pin 2 | as pin 2 | §7.1 p.14; §7.10 p.17 |
| 7 | OUT2 | analog_out | out | as pin 1 | as pin 1 | §7.1 p.14; §7.10 p.17 |
| 8 | V+ | power_in | in | (V+)-(V-) 7 V abs max; 1.8 to 5.5 V recommended | 60 µA per channel typ; Vos ±0.4 mV typ, ±1.6 mV max at 25 °C | §7.1 p.14; §7.3 p.14; §7.10 p.17 |
