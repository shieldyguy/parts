# INA180A2IDBVR(LX) — lingxingic clone of TI INA180A2, gain 50, pinout A

- datasheet: docs/ref/INA180.pdf (CleanPAP design/2026-08-28-motor-blocks) — TI SBOS741H, July 2022 (the original; clone claims pin and spec compatibility)
- package: SOT-23-5
- supply pin: 5 (VS)
- extracted: 2026-08-28

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 5 | VS | power_in | in | 2.7-5.5 V | 100 nF bypass required | §6 p.4, §9.1 p.21 |
| 2 | GND | ground | - | - | ADC ground reference here | §6 p.4 |
| 3 | IN+ | analog_in | in | -0.2 to 26 V cm; 26 V diff | load side of low-side shunt | §6 p.4 |
| 4 | IN- | analog_in | in | -0.2 to 26 V cm | ground side of low-side shunt | §6 p.4 |
| 1 | OUT | analog_out | out | ~0 to VS-0.1 V | 50 x (IN+ - IN-); unidirectional, sits at 0 | §6 p.4, §9.2 p.25 |
