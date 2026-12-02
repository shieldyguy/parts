# XC9141A50CMR-G — Torex XC9141 type A, 5.0 V fixed synchronous step-up, PWM only, 1.2 MHz, SOT-25

- datasheet: datasheet.pdf — Torex ETR04018-002, XC9141/XC9142 Series (34 pages)
- package: SOT-25. Pins: 1 CE, 2 GND, 3 BAT, 4 VOUT, 5 Lx (the filed symbol names them CE, GND, VBAT, VOUT, LX).
- version: A = PWM only (XC9141), current limit without latch, CL auto-discharge, complete output disconnect at
  CE low; 50 = 5.0 V; C = 1.2 MHz (selection guide p.5). The only XC9141 JLC stocks (2,193 on 2 December 2026).
- supply pin: 3 (BAT)
- extracted: 2026-12-02

Drafted by Claude from the datasheet, 2026-12-02; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | CE | logic_in | in | -0.3 to 7.0 V abs max; 0 to 6.0 V | VCEH 0.80 V min, VCEL 0.20 V max, ICEH/ICEL ±0.1 µA. No hysteresis on the charts (both edges about 0.57 V at 25 °C). "Do not leave the CE pin open"; a resistor to BAT or GND is 1 MΩ or less (note 7). | p.6, p.8, p.15, p.22 |
| 2 | GND | ground | - | 0 V | Reinforce the copper round this pin (notes 4, 5; layout p.16). | p.15, p.16 |
| 3 | BAT | power_in | in | -0.3 to 7.0 V abs max; 6.0 V operating max | Input 0.65 to 6.0 V; starts at 0.90 V max (1 kΩ), holds to 0.65 V. CIN as close as possible to BAT and GND (p.16). Above about VOUT(T), the P-channel passes BAT straight through (note 15); DMIN 0 % at VOUT(T) + 0.5 V; note 13: may oscillate intermittently when the step-up difference is small. | p.1, p.6, p.7, p.15, p.16 |
| 4 | VOUT | power_out | out | -0.3 to 7.0 V abs max | 4.900 / 5.000 / 5.100 V. Two or more 10 µF (GRM188R60J106ME84 or more) above 200 mA. **No other supply may drive this pin** (p.5 note *2, note 8). CE low: output disconnected, CL discharged through RDCHG 100 / 180 / 400 Ω. | p.5, p.8, p.9, p.11, p.15 |
| 5 | Lx | power_out | out | -0.3 to 7.0 V abs max | Switch node, 1.02 / 1.20 / 1.38 MHz. RLXP and RLXN 0.3 Ω typ. Current limit 1.07 / 1.30 / 2.30 A on the N-channel only; **the P-channel is not limited** and a short with VBAT > VOUT "may destroy" the IC (note 9). | p.7, p.9, p.13, p.15 |

Supply: IDD 0.781 mA typ, 1.5 mA max switching at no load (VOUT = VBAT = 4.8 V); about 3 mA from a cell at no load
with coil losses (efficiency 4 % at 0.1 mA, p.17). Stand-by 0.0 / 1.0 µA. Soft-start 0.6 / 1.0 / 2.5 ms. Pd 600 mW at
25 °C, 240 mW at 85 °C (θJA 166.67 °C/W on Torex's 40 x 40 mm board), TJ 125 °C, Topr -40 to 85 °C.
**No thermal shutdown anywhere in the datasheet.** Note 12: overshoot possible at start with heavy load and large CL.
