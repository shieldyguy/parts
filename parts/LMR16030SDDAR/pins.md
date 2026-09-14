# LMR16030SDDAR — 4.3 V–60 V input, 3 A non-synchronous buck, adjustable, external soft-start

- datasheet: datasheet.pdf — Texas Instruments SNVSAH9B, December 2015, revised March 2021
- package: HSOIC-8 (DDA) with thermal pad, pin 9 in the filed symbol
- supply pin: 2 (VIN)
- extracted: 2026-09-14

The S suffix is the soft-start version: pin 6 is SS. The P version puts PGOOD on pin 6; the two
are not interchangeable on a board that uses pin 6. Non-synchronous: a catch Schottky from SW to
GND is required. Internally compensated, so there is no COMP pin. VFB 0.750 V typ (0.735–0.765 V
over -40 to 125 °C). High-side current limit 3.80 / 4.75 / 5.70 A min/typ/max.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | BOOT | power_in | in | Abs max -0.3 V to 71 V to GND; 6.5 V BOOT to SW; recommended ≤66 V | 0.1 µF X5R/X7R ≥16 V from BOOT to SW | Table 5-1 p.3; §6.1 p.4; §6.3 p.4; §8.2.2.8 p.22 |
| 2 | VIN | power_in | in | Abs max -0.3 V to 65 V; recommended 4.3 V–60 V; UVLO rising 3.8/4.0/4.2 V | 4.7–10 µF X5R/X7R rated ~2x VIN plus 0.1 µF, as close to the pin as possible | Table 5-1 p.3; §6.1 p.4; §6.3 p.4; §8.2.2.7 p.22 |
| 3 | EN | analog_in | in | Abs max -0.3 V to 65 V; recommended 0–60 V; disabled below 1.2 V | Internal pull-up current source: float or tie to VIN to run; a divider from VIN sets a system UVLO | Table 5-1 p.3; §6.1 p.4; §7.3.6 p.13 |
| 4 | RT/SYNC | analog_in | in | Abs max -0.3 V to 3.6 V; recommended 0–3.3 V | Must not float or short to GND. RT(kΩ) = 42904 × fSW(kHz)^-1.088; 49.9 k = 500 kHz. 200 kHz–2.5 MHz | Table 5-1 p.3; §6.1 p.4; §7.3.8 p.14 |
| 5 | FB | analog_in | in | Abs max -0.3 V to 7 V; recommended 0–5 V; regulates to 0.750 V | RFBT = (VOUT - 0.75)/0.75 × RFBB; do not short to GND in operation | Table 5-1 p.3; §6.1 p.4; §6.5 p.6; Eq. 7 p.20 |
| 6 | SS | analog_in | in | Abs max -0.3 V to 5 V; recommended 0–3 V; 3 µA charging current | CSS to GND: tSS(ms) = CSS(nF) × 0.75 / 3; 47 nF gives 11.8 ms | Table 5-1 p.3; §6.1 p.4; §7.3.7 p.14 |
| 7 | GND | ground | - | 0 V | System ground | Table 5-1 p.3 |
| 8 | SW | power_out | out | Abs max -3 V to 65 V; recommended -1 V to 60 V; peak current limited at 3.80–5.70 A | Switch node to the inductor; catch diode cathode here. Inductor saturation must exceed 5.7 A | Table 5-1 p.3; §6.1 p.4; §6.5 p.6; §8.2.2.4 p.20 |
| 9 | EP | ground | - | 0 V | Thermal pad: the die's heat path, must go to the ground plane | Table 5-1 p.3 |
