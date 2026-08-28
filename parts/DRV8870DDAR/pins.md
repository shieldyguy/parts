# DRV8870DDAR — 3.6 A brushed-DC H-bridge, PWM in, current regulation via ISEN

- datasheet: docs/ref/DRV8870.pdf (CleanPAP design/2026-08-28-motor-blocks) — TI SLVSCY8B, July 2016
- package: HSOP-8 PowerPAD (DDA), pad = GND
- supply pin: 5 (VM)
- extracted: 2026-08-28

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 5 | VM | power_in | in | 6.5-45 V; 50 V abs max | 100 nF at pin + bulk | §5 p.3, §8.2 p.11 |
| 1,9 | GND, pad | ground | - | - | pad to GND plane | §5 p.3 |
| 3,2 | IN1,IN2 | logic_in | in | -0.3 to 7 V | internal pull-downs; both low 1 ms = sleep | §5 p.3, §7.3 p.8 |
| 4 | VREF | analog_in | in | 0.3-5 V; 6 V abs max | I_TRIP = VREF / (10 x R_ISEN) | §5 p.3, eq.1 p.9 |
| 6,8 | OUT1,OUT2 | power_out | out | 0 to VM, 3.6 A pk | -0.7 to VM+0.7 abs | §5 p.3, §6.1 p.3 |
| 7 | ISEN | power | - | 1 V abs max | bridge ground leg; sense resistor to GND | §5 p.3, §6.1 p.3 |
