# TPS7A0533PDBZR — 1 µA IQ, 200 mA LDO, 3.3 V fixed, active output discharge (SOT-23-3, DBZ)

- datasheet: datasheet.pdf — Texas Instruments SBVS254D, February 2018, revised August 2019
- package: DBZ (SOT-23), 3-pin; pin numbers from the DBZ drawing in §5 p.4 and the DBZ column of Pin Functions, p.5. The family's DBV, DQN and YKA packages number their pins differently and carry an EN pin; DBZ has none
- supply pin: 3 (IN)
- extracted: 2026-12-27, by Claude from the datasheet; not measured.

Recommended operating conditions (§6.3, p.6): VIN 1.4 to 5.5 V; IOUT 0 to 200 mA (10 µA
minimum for the accuracy figures); CIN 1 µF nominal; COUT 0.47 µF min, 1 µF nominal, 22 µF max;
TJ -40 to 125 °C. The capacitor values already allow for about 50 % loss of effective capacitance
under bias and temperature; ceramic X7R, X5R or C0G, not Y5V (§8.1.1, p.22). No ESR window is given.
Absolute maximum (§6.1, p.6): VIN -0.3 to 6.0 V; VOUT -0.3 V to the lesser of VIN + 0.3 V or 3.6 V;
output current internally limited; TJ -40 to 125 °C; Tstg -65 to 150 °C. ESD HBM ±1000 V, CDM ±500 V
(§6.2, p.6). Dropout at 200 mA for the 3.3 V option in DBZ: 245 mV max over TJ -40 to 125 °C,
222 mV max over -40 to 85 °C (p.8) — the 235 / 212 mV rows are the other packages — so 3.3 V out
holds from VIN 3.55 V. Accuracy ±1 % at 25 °C, ±3 % over temperature (p.7). IGND 1 µA typ, 3 µA max
at IOUT 1 µA; 6 µA typ at 200 mA (p.1, p.7). UVLO 1.3 V typ rising, 40 mV hysteresis (p.8).
Thermal shutdown 160 °C, reset 140 °C (p.8). The "P" in the part number is the active output
discharge option (Table 3, §11.1.2, p.29): a 120 Ω pulldown on OUT when the device is disabled,
in UVLO or in thermal shutdown (§7.3.2, p.19; p.8). With no EN pin in DBZ, it acts only in UVLO
and thermal shutdown.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | GND | ground | - | reference for every voltage | Must be connected to ground on the board | Pin Functions p.5; §6.1 note 2 p.6 |
| 2 | OUT | power_out | out | -0.3 V to the lesser of VIN + 0.3 V or 3.6 V abs max; 3.3 V regulated | 3.3 V, ±1 % at 25 °C, ±3 % over TJ -40 to 125 °C (IOUT ≥ 10 µA). Driven by the regulator, never fed from outside. Needs a capacitor to GND for stability: 0.47 µF min, 1 µF nominal, 22 µF max. Current limit 210 mA min, 450 typ, 700 max; short-circuit current 65 mA typ, 150 max (foldback). 120 Ω active discharge to GND in UVLO or thermal shutdown; do not rely on it to discharge a large output capacitance after VIN collapses, reverse current limited to 5 % of rated current | Pin Functions p.5; §6.1 p.6; §6.3 p.6; p.7; p.8; §7.3.2 p.19 |
| 3 | IN | power_in | in | -0.3 to 6.0 V abs max; 1.4 to 5.5 V recommended operating | Supply for the regulator. 1 µF ceramic at the pin (not needed for stability; recommended when the source impedance is over 0.5 Ω). UVLO 1.21 / 1.3 / 1.37 V rising (min/typ/max), 1.17 to 1.33 V falling. Below 15 °C ambient, ramp IN down over no less than 10 ms or the next start-up may be partial | Pin Functions p.5; §6.1 p.6; §6.3 p.6; p.8; §8.1.2-8.1.3 p.22 |
