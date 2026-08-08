# INA381A2QDGSRQ1 — 26 V, high-speed current-sense amplifier with integrated comparator

- datasheet: datasheet.pdf — TI SBOS848B, December 2017, revised October 2019
- package: VSSOP-10 (DGS) — netlist uses pins 1,2,3,4,5,7,8,9,10, confirming DGS (10-pin), NOT the 8-pin DSG (WSON). Pin numbering below is DGS-only; DSG renumbers every pin.
- supply pin: 2 (VS+) — symbolic limits below (`VS+0.3`, etc.) resolve against this pin
- gain: A2 suffix = 50 V/V (fixed internal gain; §1 Features p.1, confirmed in §6.5 Electrical Characteristics "Output/Gain" table p.5). Full family for reference: A1=20, A2=50, A3=100, A4=200 V/V.
- extracted: 2026-08-04

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | IN+ | analog_in | in | Common-mode abs max GND-0.3 to 26 V; differential (VIN+ − VIN−) abs max −26 to 26 V | High-side current-sense input, connect to supply side of shunt. Recommended operating VCM is −0.2 to 26 V (much higher than VS — that's the point of a high-side sense amp). Input voltage may exceed the abs-max shown without damage if terminal current is limited to 5 mA (note 3). | §6.1 Abs Max Ratings p.4; §6.3 Recommended Operating Conditions p.4; §5 Pin Config p.3 |
| 2 | VS+ | power_in | in | Abs max 6 V (no min stated) | Power supply. Recommended operating range 2.7 V to 5.5 V. | §6.1 p.4; §6.3 p.4; §5 p.3 |
| 3 | ALERT | logic_od | out | Abs max GND-0.3 to 6 V — rated independently of VS, not VS+0.3 | Overlimit alert, active-low, open-drain. VOL = 70–300 mV typ/max at IOL=3 mA; leakage 0.1–1 µA at VOH=3.3 V. Configurable transparent or latched mode. | §6.1 p.4; §6.5 Electrical Characteristics p.5; §5 p.3 |
| 4 | RESET | logic_in | in | Abs max GND-0.3 to (VS)+0.3 | Digital input; selects transparent vs. latch alert mode. VIH 1.4–6 V, VIL 0–0.4 V. | §6.1 p.4; §6.5 p.5; §5 p.3 |
| 5 | GND | ground | — | — | Device ground. Also the thermal reference for this package (DGS/VSSOP-10 has no separate physical thermal pad — that's DSG/WSON-8 only). | §5 p.3 |
| 6 | NC | nc | — | — | No internal connection. May be left floating, grounded, or tied to supply. | §5 p.3 |
| 7 | CMPREF | analog_in | in | Abs max GND-0.3 to (VS)+0.3 | Comparator reference (threshold) input. | §6.1 p.4; §5 p.3 |
| 8 | CMPIN | analog_in | in | Abs max GND-0.3 to (VS)+0.3 | Comparator signal input. | §6.1 p.4; §5 p.3 |
| 9 | VOUT | analog_out | out | Abs max GND-0.3 to (VS)+0.3. Swing (RL=10kΩ to GND): high side to within 20–50 mV of VS rail, low side to within 0.5–5 mV of GND | Current-sense amplifier output, RTI gain = 50 V/V for the A2 variant. | §6.5 p.5 (Voltage Output rows); §6.1 p.4; §5 p.3 |
| 10 | IN− | analog_in | in | Common-mode abs max GND-0.3 to 26 V; differential (VIN+ − VIN−) abs max −26 to 26 V | Connect to load side of shunt. Same abs-max terms as IN+ (note 2/3: differential is defined as VIN+ minus VIN−; overvoltage tolerated if current limited to 5 mA). | §6.1 p.4; §6.3 p.4; §5 p.3 |
