# TPS3808G01DRVR — TI supervisor with programmable delay and manual reset, adjustable threshold (0.405 V)

- datasheet: datasheet.pdf — Texas Instruments TPS3808, SBVS050K, May 2004, revised October 2015
- package: DRV, 6-pin WSON 2 x 2 mm with thermal pad — matches the filed footprint WSON-6_L2.0-W2.0-P0.65-BL-EP
- supply pin: 1 (VDD)
- extracted: 2026-11-30

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VDD | power_in | in | 1.7 to 6.5 V operating; abs max -0.3 to 7 V | 2.4 µA typical at 3.3 V, 5 µA max (6 µA max at 6.5 V). 0.1 µF ceramic close to the pin. RESET is defined from VDD 0.8 V up (VPOR, at 15 µA), undefined below | p.4; p.5 (7.1, 7.3); p.6 (7.5); p.14 |
| 2 | SENSE | analog_in | in | 0 to 6.5 V operating; abs max -0.3 to 7 V; threshold VIT 0.405 V falling, ±1 % typical, ±2 % over -40 to 125 C; hysteresis 1.5 % typical, 3 % max; input current ±25 nA max at VIT | the monitored voltage through a divider: VIT' = (1 + R1/R2) x 0.405 V, 1 nF across R2 in the figure. A dip shorter than about 20 µs is ignored (longer at small overdrive, figure 14); SENSE falling to RESET low 20 µs typical | p.3; p.6; p.7 (7.6); p.11 (figure 9); p.14, p.15 (figure 14) |
| 3 | CT | analog_in | in | abs max -0.3 V to VDD + 0.3 V | delay after SENSE is good again: capacitor to ground, delay (s) = CT (nF) / 175 + 0.0005, 1.25 ms to 10 s, CT 100 pF or more, a low-leakage capacitor (220 nA charges it to 1.23 V); 180 nF is 0.7 / 1.2 / 1.7 s min / typ / max, so about ±42 %. Open: 20 ms (12 to 28). To VDD through 40 to 200 kΩ: 300 ms (180 to 420) | p.4; p.7 (7.6); p.11 (8.3.2, equation 1) |
| 4 | MR | logic_in | in | 0 to 6.5 V; VIL 0.3 VDD max, VIH 0.7 VDD min; abs max -0.3 to 7 V | low asserts RESET; 90 kΩ (70 min) pull-up to VDD inside, may be left open when unused; MR to RESET 150 ns typical | p.4; p.6; p.7; p.12 (8.3.3) |
| 5 | GND | ground | - | 0 V | | p.4 |
| 6 | RESET | logic_od | out | 0 to 6.5 V, may be pulled above VDD; abs max -0.3 to 7 V | open drain, active low; sinks up to 5 mA (abs max ±5 mA); VOL 0.4 V max at 1 mA for VDD 1.8 V or more, 0.3 V at 0.4 mA for VDD 1.3 to 1.8 V; leakage 300 nA max when off. Low low while SENSE is under VIT or MR is low, and for the delay after. Pull-up 10 kΩ to 1 MΩ | p.4; p.5 (7.3); p.6 (7.5); p.12 (8.3.4) |
| 7 | PAD | ground | - | 0 V | thermal pad: to the ground plane | p.4 |

Other figures: operating -40 to 125 C junction (1.65 V minimum supply from 0 to 85 C). ESD 2 kV HBM, 500 V CDM (p.5).
