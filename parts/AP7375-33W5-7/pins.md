# AP7375-33W5-7 — 300 mA wide-input LDO, 45 V input, 3.3 V fixed (SOT25, package code W5)

- datasheet: datasheet.pdf — Diodes Incorporated DS44490 Rev. 8-2, March 2025
- package: SOT-23-5 as JLC names the footprint; Diodes calls it SOT25, package code W5 (not WR, whose pin order differs); pin numbers from the W5 pin assignment, p.1, and the Pin Descriptions table, column SOT25 (W), p.2
- supply pin: 1 (VIN)
- extracted: 2026-12-27, by Claude from the datasheet; not measured.

Recommended operating conditions (p.4): VIN 3.0 to 45 V; VOUT up to 5 V; TJ -40 to 125 °C;
CIN 1 µF typ; COUT 1 µF min, 10 µF typ. Absolute maximum (p.3): VIN -0.3 to 55 V; VOUT -0.3
to 6 V; VOUT to VIN -55 to 0.3 V; VEN -0.3 to 55 V; IOUT internally limited; TJ 150 °C; TA
-40 to 85 °C (listed there as operating ambient); Tstg -40 to 150 °C; ESD HBM 4 kV, CDM
1.5 kV. θJA 153 °C/W in SOT25 (p.3), θJC 54 °C/W (p.4). Every figure of the Electrical
Characteristics (p.4) is at TA = 25 °C, IOUT 1 mA, CIN 1 µF, COUT 10 µF, VIN = VOUTNOM + 2 V
unless the row says otherwise; the sheet gives no figure over temperature. Output accuracy
±2 % at VIN 12 V, IOUT 10 mA, at 25 °C only. Dropout 50 mV max at 10 mA, 360 mV max at 100 mA
(VIN = VOUTNOM - 0.1 V); per Note 5 the internal circuitry is not fully operating until VIN is
the greater of 3 V or VOUT + VDROPOUT(MAX). IQ 2.1 µA typ, 5 µA max at VIN 12 V, no load.
Thermal shutdown 150 °C typ, 20 °C hysteresis (p.4, guaranteed by design).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VIN | power_in | in | -0.3 to 55 V abs max; 3.0 to 45 V recommended operating | Input voltage, and the pin a symbolic VIN resolves against. 1 µF ceramic from VIN to GND, close to the device; more capacitance may be added without limit | p.1; p.2; p.3; p.4; Input Capacitor p.10 |
| 2 | GND | ground | - | reference for every voltage | Ground | p.1; p.2 |
| 3 | EN | logic_in | in | -0.3 to 55 V abs max (EN to GND), independent of VIN | Enable: high 1 V min (VENH, enabled), low 0.4 V max (VENL, disabled), both at TA 25 °C. The sheet has no sentence on an open EN and prints no EN pull-up or input current. What it shows: the typical application circuit labels the pin "EN (optional)" with a switch marked ON/OFF, the SOT23 and SOT89 options have no EN pin at all, and the block diagram shows EN into an ON/OFF control with no pull drawn. By those, an open EN is on; this is what the sheet shows, not a guaranteed figure | p.2 Typical Applications Circuit; p.2 Pin Descriptions; p.3 block diagram and abs max; p.4 |
| 4 | NC | nc | - | no internal connection | Not connected internally; the sheet recommends connecting it to GND for more copper and heat spreading | p.1; p.2 |
| 5 | VOUT | power_out | out | -0.3 to 6 V abs max, and no more than 0.3 V above VIN | Regulated 3.3 V, ±2 % at 25 °C (VIN 12 V, IOUT 10 mA). Output current 300 mA min, 350 mA typ; current limit 500 mA typ, short-circuit protected. Driven by the regulator, never fed from outside. Needs 1 µF minimum (10 µF typical), ceramic X7R or X5R, close to VOUT and GND | p.1; p.2; p.3; p.4; Output Capacitor p.10 |
