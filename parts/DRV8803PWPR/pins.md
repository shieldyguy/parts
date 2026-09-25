# DRV8803PWPR — TI DRV8803, quad protected low-side driver, HTSSOP-16 with pad

- datasheet: datasheet.pdf — TI SLVSAW5D, December 2024
- package: HTSSOP-16 (PWP), pad 17 to GND
- supply pin: 1 (VM)
- extracted: 2026-09-25

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VM | power_in | in | -0.3 to 65 V abs max | operating 8.2-60 V; 1.6-2.1 mA at 24 V | §6.1, §6.3, §6.5 |
| 2 | VCLAMP | power_in | in | -0.3 to 65 V abs max | common cathode of the four clamp diodes; to VM or a zener to VM; diodes 1 A DC, 2 A peak | §6.1, §7.3 |
| 3 | OUT1 | power_out | out | -0.3 to 65 V abs max | low-side NMOS, 500 mOhm typ; 2 A one channel / 1 A four on (25 C, pad on plane); OCP 2.3-3.8 A, 3.5 us deglitch, retry after 1.2 ms | §6.3, §6.5 |
| 4 | OUT2 | power_out | out | as OUT1 | | §6.5 |
| 6 | OUT3 | power_out | out | as OUT1 | | §6.5 |
| 7 | OUT4 | power_out | out | as OUT1 | | §6.5 |
| 5, 12, 17 | GND | ground | - | - | pad is the FETs' source and the heat path | §4 |
| 8 | nENBL | digital_in | in | -0.5 to 7 V abs max | low enables outputs; 100 k pulldown | §4, §6.5 |
| 9 | RESET | digital_in | in | -0.5 to 7 V abs max | high resets logic and OCP; 100 k pulldown; internal power-up reset | §4, §7.4 |
| 14 | IN1 | digital_in | in | -0.5 to 7 V abs max | high pulls OUT1 low; VIH 2 V, VIL 0.7 V max; 100 k pulldown | §6.5 |
| 13 | IN2 | digital_in | in | as IN1 | | §6.5 |
| 11 | IN3 | digital_in | in | as IN1 | | §6.5 |
| 10 | IN4 | digital_in | in | as IN1 | | §6.5 |
| 16 | nFAULT | open_drain | out | -0.5 to 7 V abs max, 20 mA | low on OCP or TSD; VOL 0.5 V at 5 mA | §6.1, §6.5 |
| 15 | NC | - | - | - | no connection | §4 |

Thermal: RθJA 39.6 C/W (PWP), TSD about 150 C.
