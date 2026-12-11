# TPS7A2033PDBVR — 300 mA ultra-low-noise, low-IQ LDO, 3.3 V fixed (SOT-23-5, DBV)

- datasheet: datasheet.pdf — Texas Instruments SBVS338H, March 2020, revised July 2024
- package: DBV (SOT-23), 5-pin; pin numbers from Figure 4-4 and Pin Functions: X2SON, SOT-23, p.4
- supply pin: 1 (IN)
- extracted: 2026-12-10, by Robbie from the datasheet; not measured.

Recommended operating conditions (§5.3, p.5): VIN 1.6 to 6.0 V; VEN 0 to 6.0 V;
IOUT 0 to 300 mA; CIN 1 µF nominal (not needed for stability, 0.47 µF effective
recommended against source impedance, note 2); COUT 1 to 200 µF, 0.47 µF to 200 µF
effective required for stability (note 3), ESR 100 mΩ max; TJ -40 to 125 °C.
Absolute maximum (§5.1, p.5): VIN -0.3 to 6.5 V; VEN -0.3 to 6.5 V; VOUT the lesser of
6.5 V or VIN + 0.3 V; TJ 150 °C; Tstg -65 to 150 °C. ESD HBM ±2000 V, CDM ±750 V (§5.2,
p.5). RθJA 187.1 °C/W in DBV (§5.4, p.6). Thermal shutdown 165 °C rising, 140 °C
falling (§5.5, p.7).
Output tolerance ±1.5 % for VOUT ≥ 2.8 V in DBV, VIN from VOUT + 0.3 V to 6.0 V, 1 mA to
300 mA (§5.5, p.6). Dropout 145 mV max at 300 mA, 2.5 V ≤ VOUT < 5.5 V, DBV (§5.5, p.6),
so 3.3 V out holds from VIN 3.45 V at full load. IQ 6.5 µA typ, 8.5 µA max at 25 °C;
shutdown 0.07 µA typ (§5.5, p.6). PSRR 95 dB at 1 kHz (20 mA), 92 dB at 1 kHz (300 mA);
noise 7 µVrms at 300 mA, 10 Hz to 100 kHz (§5.5, p.7). Start-up 750 µs typ, 1150 µs max
from EN high (§5.6, p.7), internal soft start. Current limit 360 mA min, 520 mA typ;
short-circuit 160 mA typ (§5.5, p.7). UVLO 1.35 V typ rising (DBV). Reverse current from
OUT to IN is to be held under 5 % of the rated current, briefly (§6.3.7, p.26).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | IN | power_in | in | -0.3 to 6.5 V abs max; 1.6 to 6.0 V recommended operating | Supply for the regulator. 1 µF nominal at the pin, as close to IN and GND as possible; not required for stability, but 0.47 µF effective is recommended against source resistance and inductance | Pin Functions p.4; §5.1 p.5; §5.3 p.5 |
| 2 | GND | ground | - | reference for every voltage | Common ground | Pin Functions p.4 |
| 3 | EN | logic_in | in | -0.3 to 6.5 V abs max; 0 to 6.0 V recommended operating | Low below 0.3 V (VEN(LOW) max) turns the regulator off and discharges OUT; high above 0.9 V (VEN(HI) min) runs it. Internal 500 kΩ pulldown holds it off when open, disconnected once EN is high; leakage 90 nA typ, 250 nA max at 6 V. Tie to IN to run always on | Pin Functions p.4; §5.1 p.5; §5.3 p.5; §5.5 p.7 |
| 4 | N/C | nc | - | no internal connection | leave open | Pin Functions p.4 |
| 5 | OUT | power_out | out | 0 to 3.3 V | 3.3 V ±1.5 % from 1 mA to 300 mA (DBV, VOUT ≥ 2.8 V). Driven by the regulator, never fed from outside: abs max the lesser of 6.5 V or VIN + 0.3 V. Needs 0.47 µF to 200 µF effective, ESR 100 mΩ max, for stability. 150 Ω internal pulldown discharges it while EN is low. Current limit 360 mA min | Pin Functions p.4; §5.1 p.5; §5.3 p.5; §5.5 pp.6-7 |
