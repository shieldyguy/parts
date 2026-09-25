# TPS4H160BQPWPRQ1 — TI TPS4H160-Q1 version B, quad 160 mOhm smart high-side switch, current-sense output

- datasheet: datasheet.pdf — TI SLVSCV8E, June 2025
- package: HTSSOP-28 (PWP), pad 29 to GND or floating
- supply pin: 20-23 (VS)
- extracted: 2026-09-25

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 20-23 | VS | power_in | in | 48 V abs max for t < 400 ms; -36 V reverse | operating 4-40 V (3.4 V features to spec) | §6.1, §6.3 |
| 27, 28 | OUT1 | power_out | out | VS - 70 V to VS | 160 mOhm; clamps VDS at 50-70 V on inductive turn-off, 40 mJ single pulse per channel | §6.1, §6.5 |
| 25, 26 | OUT2 | power_out | out | as OUT1 | | §6.5 |
| 17, 18 | OUT3 | power_out | out | as OUT1 | | §6.5 |
| 15, 16 | OUT4 | power_out | out | as OUT1 | | §6.5 |
| 1, 12, 29 | GND | ground | - | -100 to 250 mA on GND | | §6.1 |
| 3-6 | IN1-IN4 | digital_in | in | -0.3 to 7 V abs max, 5 V recommended | VIH 2 V; 100-250 k pulldown | §6.1, §6.5 |
| 14 | DIAG_EN | digital_in | in | -0.3 to 7 V abs max | high enables CS and diagnostics; 200-350 k pulldown | §6.5 |
| 7 | SEH | digital_in | in | -0.3 to 7 V abs max | CS select high bit; pulldown | Table 7-1 |
| 8 | SEL | digital_in | in | -0.3 to 7 V abs max | CS select low bit; 00 = ch1 ... 11 = ch4; tSEx 50 us | Table 7-1, §6.6 |
| 13 | THER | digital_in | in | -0.3 to 7 V abs max | low = auto-retry after TSD, high = latch; pulldown | §7.3 |
| 9 | FAULT | open_drain | out | -0.3 to 7 V abs max, 10 mA | any channel's fault; VOL 0.2 V at 2 mA | §6.1, §6.5 |
| 10 | CS | analog_out | out | 0-4 V linear; 4.5-6.5 V on a fault (VS >= 7 V), 15 mA drive | IOUT / 300, +-15 % above 25 mA; settles 150 us after IN rises | §6.5, §6.6 |
| 11 | CL | analog_out | out | 0.8 V threshold | R to GND sets the limit: 0.8 x 2500 / R, +-15 % for 0.5-7 A; CL to GND = internal 8-14 A | §6.5, Eq.10 |
| 2, 19, 24 | NC | - | - | - | no connection | §4 |

Thermal: RθJA 32.7 C/W, TSD 160-175 C, thermal swing at 60 C.
