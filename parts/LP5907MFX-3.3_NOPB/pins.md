# LP5907MFX-3.3/NOPB — 250 mA low-noise, low-IQ LDO, 3.3 V fixed (SOT-23-5, DBV)

- datasheet: datasheet.pdf — Texas Instruments SNVS798Q, April 2012, revised July 2025
- package: DBV (SOT-23), 5-pin; pin numbers from Figure 4-3 and Table 4-2, p.3
- extracted: 2026-09-05, by Robbie from the datasheet; not measured, not yet checked by Chris

Recommended operating conditions (§5.3, p.4): VIN 2.2 to 5.5 V; VEN 0 to 5.5 V;
IOUT 0 to 250 mA; TJ -40 to 125 °C; TA -40 to 85 °C. Absolute maximum (§5.1, p.4):
VIN -0.3 to 6 V; VEN -0.3 to 6 V; VOUT the lesser of VIN + 0.3 V or 6 V; TJ 150 °C;
thermal shutdown 160 °C typ with 15 °C hysteresis (§5.5, p.5). Dropout 120 mV typ,
250 mV max at 250 mA in SOT-23 (§5.5, p.5), so 3.3 V out holds from VIN 3.55 V.
Output tolerance ±2 % over 1 mA to 250 mA (§5.5, p.5). Stable with 1 µF ceramic in
and out, 0.7 µF minimum over temperature and tolerance, X7R recommended, ESR 5 to
500 mΩ (§5.6, p.6). IQ 12 µA typ enabled, 0.2 µA disabled (§5.5, p.5).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | IN | power | in | 2.2 to 5.5 V operating; -0.3 to 6 V abs max | 1 µF ceramic at this pin | Table 4-2 p.3; §5.1, §5.3 p.4 |
| 2 | GND | ground | - | reference for every voltage | | Table 4-2 p.3 |
| 3 | EN | input | in | VIL 0.4 V max, VIH 1.2 V min; 0 to 5.5 V operating, 6 V abs max; 5.5 µA at 5.5 V | internal 1 MΩ pulldown holds the regulator off; may be tied to IN to run always on | Table 4-2 p.3; §5.5 p.6 |
| 4 | N/C | nc | - | no internal connection | leave open | Table 4-2 p.3 |
| 5 | OUT | power | out | 3.3 V ±2 %, 0 to 250 mA; abs max the lesser of VIN + 0.3 V or 6 V | 1 µF ceramic minimum, 10 µF max; 230 Ω internal pulldown discharges OUT when EN is low | Table 4-2 p.3; §5.5 p.5; §5.6 p.6 |
