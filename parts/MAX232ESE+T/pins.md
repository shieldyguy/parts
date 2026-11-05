# MAX232ESE+T — Maxim +5 V dual RS-232 driver/receiver with charge pump, 1.0 uF caps, 16 narrow SO

- datasheet: datasheet.pdf — Maxim MAX220-MAX249, 19-4323, Rev 16, 7/10
- package: 16 Narrow SO (E: -40 to 85 C)
- supply pin: 16 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. The MAX232 (not the 232A) falls under the MAX223/MAX230-MAX241 ratings and characteristics tables; it needs 1.0 uF for C1 to C4 (and the VCC bypass C5). VCC 5 V +/-10 %. The charge pump makes V+ about +10 V and V- about -10 V.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | C1+ | passive | - | 0 to V+ | doubler flying cap C1 positive side, 1.0 uF | Figure 5 p.17 |
| 2 | V+ | power_out | out | VCC-0.3 to 14 V | doubler output, about +10 V unloaded; reservoir cap C3 1.0 uF to VCC or GND; abs max (VCC-0.3) to +14 V | Abs. Max. Ratings p.5; Figure 5 p.17 |
| 3 | C1- | passive | - | 0 to VCC | doubler flying cap C1 negative side | Figure 5 p.17 |
| 4 | C2+ | passive | - | 0 to V+ | inverter flying cap C2 positive side, 1.0 uF | Figure 5 p.17 |
| 5 | C2- | passive | - | (V-) to 0 | inverter flying cap C2 negative side | Figure 5 p.17 |
| 6 | V- | power_out | out | -14 to 0.3 V | inverter output, about -10 V unloaded; reservoir cap C4 1.0 uF to GND; abs max +0.3 V to -14 V | Abs. Max. Ratings p.5; Figure 5 p.17 |
| 7,14 | T2OUT, T1OUT | logic_out | out | (V-) to (V+) | RS-232 driver outputs, +/-5.0 V min, +/-7.3 V typ into 3 kOhm; abs max (V- - 0.3) to (V+ + 0.3); short to GND continuous; 300 Ohm min powered off | Abs. Max. Ratings p.5; Electrical Characteristics p.5, p.6; Figure 5 p.17 |
| 8,13 | R2IN, R1IN | logic_in | in | -30 to 30 V | RS-232 receiver inputs, +/-30 V abs max and operating range; 5 kOhm typ to GND (3 to 7); thresholds 0.8 V min low, 2.4 V max high, 0.5 V hysteresis | Abs. Max. Ratings p.5; Electrical Characteristics p.5, p.6; Figure 5 p.17 |
| 9,12 | R2OUT, R1OUT | logic_out | out | 0 to VCC | TTL/CMOS receiver outputs; VOL 0.4 V max at 3.2 mA, VOH 3.5 V min at -1 mA; abs max -0.3 to VCC+0.3 | Abs. Max. Ratings p.5; Electrical Characteristics p.6; Figure 5 p.17 |
| 10,11 | T2IN, T1IN | logic_in | in | -0.3 to VCC+0.3 | TTL/CMOS driver inputs, 400 kOhm pull-up to VCC; VIL 0.8 V max, VIH 2.0 V min | Abs. Max. Ratings p.5; Electrical Characteristics p.5; Figure 5 p.17 |
| 15 | GND | ground | - | 0 V | ground | Figure 5 p.17 |
| 16 | VCC | power_in | in | -0.3 to 6 V | +5 V +/-10 % operating; ICC 10 mA max no load | Abs. Max. Ratings p.5; Electrical Characteristics p.5 |
