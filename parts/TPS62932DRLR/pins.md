# TPS62932DRLR — 3.8 V–30 V input, 2 A synchronous buck, adjustable, 200 kHz–2.2 MHz, internally compensated, PFM at light load, soft start on pin 7

- datasheet: datasheet.pdf — Texas Instruments SLUSEA4D, June 2021, revised August 2022, the family sheet (ti.com's link for tps62932 serves this same file: the TPS62932 has no sheet of its own)
- package: SMD-8 as JLC names the footprint it files for this part (two rows of four pads at 0.5 mm pitch, the twins' SOT-583 footprint turned a quarter turn; the 3D model is the TPS62933DRLR's, seated 2026-12-27); TI's SOT-583, DRL0008A (8 pins, 0.5 mm pitch, 1.6 mm × 2.1 mm, no thermal pad; outline p.48, land pattern p.49: 8 × 0.67 × 0.3 mm pads, 1.48 mm across). Pin numbers from Figure 7-1 and Table 7-1 (p.3-4). Marking 2932 (p.44)
- supply pin: 3 (VIN)
- extracted: 2026-12-27, by Claude from the datasheet; not measured.

Page numbers are the PDF's printed pages. Operating conditions (8.3, p.5): VIN 3.8 V to 30 V, VOUT 0.8 V to 22 V,
IOUT 0 to 2 A, EN, FB and PG -0.1 V to 5.5 V, SW -0.1 V to 30 V DC (-3 V to 32 V under 10 ns), BST to SW -0.1 V to
5.5 V, TJ -40 to 150 °C. Absolute maximum (8.1, p.5): VIN -0.3 V to 32 V; EN, FB, SS/PG and RT -0.3 V to 6 V; SW -0.3 V to
32 V DC, -3 V to 33 V under 10 ns; BST -0.3 V to SW + 6 V, BST to SW -0.3 V to 6 V; TJ -40 to 150 °C (above it the life
shortens); storage -65 to 150 °C. ESD 2 kV HBM, 500 V CDM (8.2, p.5). This part is the 2 A member: PFM at light load, soft start on pin 7, spread spectrum. Adjustable only: FB
regulates to 0.8 V. Synchronous, both FETs inside (76 mΩ high side, 32 mΩ low side, typ at 25 °C, 8.5 p.6), so no catch
diode. Internally compensated, no COMP pin.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | RT | analog_in | in | Abs max -0.3 V to 6 V | Sets the switching frequency, read once when the part is enabled (fixed until the next power-up or EN toggle). Tied to GND (under 1 kΩ): 1200 kHz, 1000 min, 1350 max. Open (over 280 kΩ): 500 kHz, 450 to 550. A resistor of 8.9 kΩ to 111 kΩ to GND: 2200 kHz down to 200 kHz (Eq. 2, Figure 9-3); 71.5 kΩ gives 310 kHz, 9.09 kΩ 2100 kHz typ | Table 7-1 p.3; 8.1 p.5; 8.5 p.7; 9.3.5 Table 9-1 p.19-20 |
| 2 | EN | logic_in | in | Abs max -0.3 V to 6 V; recommended -0.1 V to 5.5 V | Rising threshold 1.21 V typ, 1.28 V max; falling 1.1 V min, 1.17 V typ. An internal pull-up of 0.7 µA typ (at 1 V) enables the part with the pin left open; 1.4 µA more flows above the threshold, the hysteresis of a UVLO divider (Figure 9-4, Eq. 3 to 5, hysteresis over 500 mV recommended). Driven by an open drain, open collector or GPIO, or by a divider from VIN that keeps the pin under 5.5 V at the highest VIN; not tied straight to a VIN above 5.5 V. Shutdown current 2 µA typ | Table 7-1 p.3; 8.1 p.5; 8.3 p.5; 8.5 p.6; 9.3.6 p.20-21 |
| 3 | VIN | power_in | in | Abs max -0.3 V to 32 V; recommended 3.8 V to 30 V | Drain of the high-side FET and the supply of the internal LDO. UVLO rising 3.4/3.6/3.8 V, falling 3.1/3.3/3.5 V, hysteresis 300 mV. Non-switching quiescent 12 µA typ (EN 5 V, FB 0.85 V); shutdown 2 µA typ. 10 µF decoupling rated above the highest input plus 100 nF straight across VIN and GND at the pins. VIN should not fall more than 0.3 V under VOUT (a Schottky from VOUT to VIN where it can) | Table 7-1 p.3; 8.1 p.5; 8.3 p.5; 8.5 p.6; 10.2.2.9 p.32; 10.3 p.38; 11 p.39 |
| 4 | GND | ground | - | 0 V | Source of the low-side FET and the controller's ground; system ground and the ground side of CIN and COUT; the path to CIN as short as possible | Table 7-1 p.3; 12.1 p.40 |
| 5 | SW | power_out | out | Abs max -0.3 V to 32 V DC, -3 V to 33 V under 10 ns; recommended -0.1 V to 30 V, -3 V to 32 V under 10 ns | Switch node: the inductor and the boot capacitor's other end. High-side peak limit 2.8/3.4/4 A, low-side valley limit 2/2.5/3 A; the output it can give is about (2.8 + 2) / 2 = 2.4 A at the least (Eq. 11). Below 65 % of the set output for 256 µs it stops for 10.5 × tSS and starts again (hiccup) | Table 7-1 p.3; 8.1 p.5; 8.3 p.5; 8.5 p.6-7; 9.3.12 p.24-25 |
| 6 | BST | power_in | in | BST to SW: abs max -0.3 V to 6 V, recommended -0.1 V to 5.5 V. BST to GND: SW + 6 V | Supply of the high-side gate drive: 100 nF ceramic, X5R or better, 16 V or more, from BST to SW; under 10 Ω may go in series to slow the SW edge. A UVLO on BST to SW pulls SW low to recharge it below 2.5 V typ | Table 7-1 p.3; 8.1 p.5; 8.3 p.5; 9.1 p.16; 10.2.2.5 p.29 |
| 7 | SS | analog_in | in | Abs max -0.3 V to 6 V (8.1, the SS/PG row) | Soft start: 4.5/5.5/6.5 µA into a capacitor to GND; the reference follows the lower of 0.8 V and the pin; tSS = CSS × 0.8 V / 5.5 µA (Eq. 6). At least 6.8 nF (about 1 ms); the pin may not be left open (Table 7-1, 10.2.2.4, 10.3). A resistor divider on it tracks another rail. Hiccup off time is 10.5 × tSS | Table 7-1 p.4; 8.1 p.5; 8.5 p.7; 9.3.7 p.21-22; 10.2.2.4 p.29; 10.3 p.38 |
| 8 | FB | analog_in | in | Abs max -0.3 V to 6 V; recommended -0.1 V to 5.5 V | Regulates to 792/800/808 mV at 25 °C, 788 to 812 mV from 0 to 85 °C, 784 to 816 mV from -40 to 150 °C. VOUT = 0.8 V × (1 + RFBT/RFBB), RFBB 10 kΩ recommended, RFBT 10 kΩ to 300 kΩ, 1 %. Leakage 0.15 µA. Above 115 % (112 to 118) the high-side FET is held off until under 110 %; under 65 % with current limit for 256 µs, hiccup | Table 7-1 p.4; 8.1 p.5; 8.3 p.5; 8.5 p.6-7; 9.3.4 p.19; 9.3.11 p.24 |

## The rest of the envelope

- Light load (9.3.2 p.18-19; 9.4.3 p.26): below half the ripple current it runs discontinuous, and once a pulse would be under the minimum peak current, 0.53 A typ for the TPS62932 (8.5 p.7), or the minimum on time, the frequency drops (PFM), bursts whose rate follows the load. Where the switching frequency must be known, the sheet says to test the PFM to CCM transition.
- Soft start: external, the SS pin (8.5 p.7 ISS; 9.3.7 p.21-22).
- Spread spectrum: yes, ±6 % about the centre at fSW / 128 (8.5 p.7-8; 9.3.10 p.23).
- Minimum on time 70 ns typ, minimum off time 140 ns typ, maximum on time 7 µs typ, none production tested (8.5 p.7).
  Past either the frequency folds back and the output stays in regulation (9.3.9 p.22-23; 9.4.7 p.27); near dropout it
  falls as far as about 140 kHz, maximum duty 98 % (9.4.6 p.26-27).
- Inductor: ripple 20 % to 60 % of the rated output current, 40 % best; saturation ideally at or above the high-side
  limit, never under the full-load peak (10.2.2.7 p.30-31). Table 10-2 (p.32) is for the TPS62933; the sheet gives none for the TPS62932, and its rule for the least ripple (10 % of the device's rated current, 10.2.2.7 p.31) is stated against 3 A.
- Thermal shutdown 165 °C typ, 30 °C hysteresis, not production tested (8.5 p.7; 9.3.13 p.25).
- RθJA 112.2 °C/W on the JEDEC board, not for design; 60.2 °C/W on TI's EVM, two layers of 2 oz copper; RθJC(top) 29.1,
  RθJB 19.3, ψJT 1.6, ψJB 19.2 °C/W (8.4 p.6).
