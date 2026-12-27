# TPS7A2030PDBVR — 300 mA low-noise, low-IQ LDO, 3.0 V fixed, active output discharge (SOT-23-5, DBV)

- datasheet: datasheet.pdf — Texas Instruments SBVS338H, March 2020, revised July 2024
- package: TSOT-23-5 as JLC names the footprint it files (the same five lands); TI's DBV (SOT-23), 5-pin; pin numbers from Figure 4-4 and the SOT-23 column of Pin Functions, p.4
- supply pin: 1 (IN)
- extracted: 2026-12-27, by Claude from the datasheet; not measured.

Recommended operating conditions (§5.3, p.5): VIN 1.6 to 6.0 V; VEN 0 to 6.0 V; IOUT 0 to 300 mA;
CIN 1 µF nominal (0.47 µF effective recommended, not needed for stability); COUT 1 µF min, 200 µF
max, ESR 100 mΩ max, with 0.47 µF effective minimum and 200 µF effective maximum required for
stability; TJ -40 to 125 °C. Ceramic X7R, X5R or C0G, not Y5V (§7.1.1, p.27). Absolute maximum
(§5.1, p.5): VIN -0.3 to 6.5 V; VEN -0.3 to 6.5 V; VOUT -0.3 V to the lesser of 6.5 V or VIN + 0.3 V;
output current internally limited; TJ -40 to 150 °C; Tstg -65 to 150 °C. ESD HBM ±2000 V, CDM ±750 V
(§5.2, p.5). Dropout at 300 mA for 2.5 V ≤ VOUT < 5.5 V in DBV: 145 mV max (p.6) — the 140 mV row
is the DQN/YCJ/YCK packages — so 3.0 V out holds from VIN 3.15 V. Accuracy ±1.5 % over line, load
1 to 300 mA and temperature for VOUT ≥ 2.8 V in DBV (p.6). IGND 6.5 µA typ, 8.5 µA max at 25 °C,
15 µA max over temperature, no load; 2 mA typ at 300 mA; shutdown 0.07 µA typ (p.6). Noise 7 µVrms
at 300 mA, 10 µVrms at 1 mA (10 Hz to 100 kHz, VOUT 2.8 V, p.7). PSRR 95 dB at 100 Hz and 1 kHz
(20 mA); 65 dB at 100 Hz, 92 dB at 1 kHz (300 mA) (p.7). UVLO 1.35 V typ rising, 1.3 V typ falling
(DBV); thermal shutdown 165 °C, release 140 °C (p.7). Start-up 750 µs typ, 1150 µs max (§5.6, p.7).
The "P" in the part number is the active output discharge option (Table 8-1, §8.1.1, p.33; §6.3.7,
p.26): a 150 Ω typ pulldown on OUT when EN is low or VIN is below UVLO.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | IN | power_in | in | -0.3 to 6.5 V abs max; 1.6 to 6.0 V recommended operating | Supply for the regulator. 1 µF nominal at the pin, recommended when the source impedance is over 0.5 Ω. UVLO 1.17 / 1.35 / 1.59 V rising, 1.11 / 1.3 / 1.55 V falling (DBV) | Pin Functions p.4; §5.1 p.5; §5.3 p.5; p.7; §7.1.2 p.27 |
| 2 | GND | ground | - | reference for every voltage | Common ground | Pin Functions p.4; §5.1 note 3 p.5 |
| 3 | EN | logic_in | in | -0.3 to 6.5 V abs max; 0 to 6.0 V recommended operating | Active high: on above VEN(HI) 0.9 V min, off below VEN(LOW) 0.3 V max, over VIN 1.6 to 6.0 V. Leakage 90 nA typ, 250 nA max at 6 V. Smart enable: an internal 500 kΩ pulldown holds the regulator off, so an open pin is off; the pulldown is disconnected once EN is driven above VEN(HI). Tie to IN to run always on. EN low discharges OUT | Pin Functions p.4; §5.1 p.5; §5.3 p.5; p.7; §6.3.2 p.24 |
| 4 | N/C | nc | - | no internal connection | leave open | Pin Functions p.4 |
| 5 | OUT | power_out | out | -0.3 V to the lesser of 6.5 V or VIN + 0.3 V abs max; 3.0 V regulated | 3.0 V ±1.5 % (DBV, VOUT ≥ 2.8 V). Driven by the regulator, never fed from outside. Needs a low-ESR capacitor to GND: 1 µF to 200 µF, ESR 100 mΩ max (0.47 µF effective min). Current limit for VOUT ≥ 1.5 V in DBV is not given (the DBV row covers VOUT < 1.5 V only: 360 / 520 / 730 mA); short-circuit 160 mA typ. 150 Ω typ active discharge to GND when EN is low or VIN is below UVLO; reverse current limited to 5 % of rated current | Pin Functions p.4; §5.1 p.5; §5.3 p.5; p.6; p.7; §6.3.7 p.26 |
