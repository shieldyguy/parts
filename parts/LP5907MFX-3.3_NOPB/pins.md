# LP5907MFX-3.3/NOPB — 250 mA low-noise, low-IQ LDO, 3.3 V fixed (SOT-23-5, DBV)

- datasheet: datasheet.pdf — Texas Instruments SNVS798Q, April 2012, revised July 2025
- package: DBV (SOT-23), 5-pin; pin numbers from Figure 4-3 and Table 4-2, p.3
- supply pin: 1 (IN)
- extracted: 2026-09-05, by Robbie from the datasheet; not measured, not yet checked by Chris.
  Pin types and the three limit cells repaired 2026-09-15 against the same revision.

Recommended operating conditions (§5.3, p.4): VIN 2.2 to 5.5 V; VEN 0 to 5.5 V;
IOUT 0 to 250 mA; TJ -40 to 125 °C; TA -40 to 85 °C. Absolute maximum (§5.1, p.4):
VIN -0.3 to 6 V; VEN -0.3 to 6 V; VOUT the lesser of VIN + 0.3 V or 6 V; TJ 150 °C;
Tstg -65 to 150 °C. ESD HBM ±2000 V, CDM ±1000 V (§5.2, p.4). Thermal shutdown
160 °C typ with 15 °C hysteresis (§5.5, p.5). Dropout at 250 mA is 250 mV max in
SOT-23 — the 120 mV typ / 200 mV max row is the DSBGA package (§5.5, p.5) — so
3.3 V out holds from VIN 3.55 V.
Output tolerance ±2 % over 1 mA to 250 mA (§5.5, p.5). Stable with 1 µF ceramic in
and out, 0.7 µF minimum over temperature and tolerance, X7R recommended, ESR 5 to
500 mΩ (§5.6, p.6). IQ 12 µA typ enabled, 0.2 µA disabled (§5.5, p.5).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | IN | power_in | in | -0.3 to 6 V abs max; 2.2 to 5.5 V recommended operating | Supply for the regulator, and the pin a symbolic VIN resolves against. The board feeds this from the 5 V rail, inside both the 5.5 V recommended maximum and the 6 V absolute maximum. 1 µF ceramic at the pin, 0.7 µF minimum over tolerance and temperature | Table 4-2 p.3; §5.1 p.4; §5.3 p.4; §5.6 p.6 |
| 2 | GND | ground | - | reference for every voltage | | Table 4-2 p.3 |
| 3 | EN | logic_in | in | -0.3 to 6 V abs max; 0 to 5.5 V recommended operating | Digital enable: low threshold 0.4 V max (VIL), high threshold 1.2 V min (VIH), both over VIN 2.2 to 5.5 V. Draws 5.5 µA typ at VEN = VIN = 5.5 V. An internal 1 MΩ pulldown holds the regulator off, so an open pin is off; tie to IN to run always on | Table 4-2 p.3; §5.1 p.4; §5.3 p.4; §5.5 p.6 |
| 4 | N/C | nc | - | no internal connection | leave open | Table 4-2 p.3 |
| 5 | OUT | power_out | out | 0 to 3.3 V | 3.3 V ±2 % from 1 mA to 250 mA (the ±3 % window applies to output options below 1.8 V, not this one). Driven by the regulator, never fed from outside: its own absolute maximum is the lesser of VIN + 0.3 V or 6 V. Short-circuit limit 250 mA min, 500 mA max. Needs 1 µF ceramic, 10 µF maximum, ESR 5 to 500 mΩ; a 230 Ω internal pulldown discharges this pin whenever EN is low | Table 4-2 p.3; §5.1 p.4; §5.5 p.5; §5.6 p.6 |
