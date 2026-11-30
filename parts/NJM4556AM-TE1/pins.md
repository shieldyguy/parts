# NJM4556AM-TE1 — Nisshinbo (JRC) dual high-current op amp

- datasheet: datasheet.pdf — Nisshinbo Micro Devices "NJM4556A Dual High Current Operational Amplifier", dated 20250306 (nisshinbo-microdevices.co.jp/en/pdf/datasheet/NJM4556A_E.pdf). The AM is the DMP8 package; its own table (p.2, "NJM4556AM / NJM4556AV") is tested on a single 9 V supply; the ±15 V swing figures are from the AD/AL table on the same page and the p.3 curves (same die per the general description, p.1).
- package: DMP-8 — matches the filed footprint DMP-8_L5.0-W5.0-P1.27-LS6.8-BL
- supply pin: 8 (V+)
- extracted: 2026-11-30

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A OUTPUT | analog_out | out | -10.5 to 10.5 V | that swing is the minimum at ±15 V supply into 150 Ω or more, which is ±70 mA (typ ±11 V); into 2 kΩ or more min ±12 V, typ ±13.5 V. The AM table at V+ 9 V, V- 0 V: at least 7.5 V sourcing 40 mA, at most 2.1 V sinking 40 mA. The swing falls off steeply past about 100 mA (curve). On ±12 V into 32 Ω expect a current-limited swing of a few volts, not the rail; package dissipation 300 mW for both halves is the real limit with headphones | p.2 (VOM1, VOM2, both tables; PD); p.3 (swing vs output current, swing vs supply) |
| 2 | A -INPUT | analog_in | in | abs max ±15 V, or the supply voltage when the supply is under ±15 V; differential abs max ±30 V; bias current typ 50 nA, max 500 nA | bipolar input: bias current through a pot wiper makes a DC offset (500 nA in 25 kΩ is 12.5 mV) | p.2 (abs max, note; IB) |
| 3 | A +INPUT | analog_in | in | as pin 2; common-mode range min ±13.5 V (typ ±14) at ±15 V; AM table at 9 V single: 1.5 V to 8 V | keep inputs 1.5 V inside the negative rail and 1 V inside the positive | p.2 (VICM, both tables) |
| 4 | V- | power_in | in | total supply abs max ±18 V (36 V); operates from ±2 V | supply current, both halves, no load: typ 9 mA, max 12 mA at ±15 V | p.1 (features); p.2 (abs max, ICC) |
| 5 | B +INPUT | analog_in | in | as pin 3 | second half | p.2 |
| 6 | B -INPUT | analog_in | in | as pin 2 | second half | p.2 |
| 7 | B OUTPUT | analog_out | out | -10.5 to 10.5 V | second half: everything as pin 1 | p.2; p.3 |
| 8 | V+ | power_in | in | as pin 4 | | p.1; p.2 |

Other figures, ±15 V, 25 C (p.2): offset typ 0.5 mV, max 6 mV; gain-bandwidth typ 8 MHz; slew rate typ 3 V/µs; noise 10 nV/√Hz typ (p.1); gain min 86 dB; operating -40 to +85 C. Not in the datasheet: a short-circuit rating, a capacitive-load limit, a thermal resistance. Distortion curve p.3: about 0.001 % at 1 kHz, 1 V rms into 200 Ω at 30 dB gain.
