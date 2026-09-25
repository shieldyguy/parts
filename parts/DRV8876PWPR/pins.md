# DRV8876PWPR — TI DRV8876, H-bridge with integrated current sense and regulation, HTSSOP-16 with pad

- datasheet: datasheet.pdf — TI SLVSDS7B, November 2019
- package: HTSSOP-16 (PWP), pad 17 to GND
- supply pin: 11 (VM)
- extracted: 2026-09-25

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 11 | VM | power_in | in | 4.5-37 V operating | 100 nF + bulk | §6.3 |
| 12 | VCP | power | - | VM - 0.3 to VM + 7 V | 100 nF 16 V to VM | §6.1, Table 1 |
| 13 | CPH | power | - | VM - 0.3 to VM + 7 V | 22 nF VM-rated to CPL | §6.1, Table 1 |
| 14 | CPL | power | - | -0.3 to VM + 0.3 V | | §6.1 |
| 8 | OUT1 | power_out | out | internally limited | 350 mOhm HS + 350 mOhm LS typ at 24 V, 1 A; 3.5 A peak; OCP 3.5-5.5 A, 3 us, retry 2 ms | §6.5 |
| 10 | OUT2 | power_out | out | as OUT1 | | §6.5 |
| 9, 15, 17 | PGND, GND | ground | - | - | | Pin Functions |
| 1 | EN/IN1 | digital_in | in | 0-5.5 V operating | VIH 1.5 V; 100 k pulldown | §6.3, §6.5 |
| 2 | PH/IN2 | digital_in | in | 0-5.5 V operating | as EN/IN1 | §6.5 |
| 3 | nSLEEP | digital_in | in | 0-5.5 V operating | high = awake; tWAKE 1 ms; 100 k pulldown | §6.5 |
| 16 | PMODE | tri_level_in | in | 0-5.5 V | low = PH/EN, high = PWM, Hi-Z = independent half-bridge; latched at wake; 44 k pulldown | Table 2 |
| 7 | IMODE | quad_level_in | in | 0-5.5 V | GND = fixed off-time + auto retry; 20 k = cycle-by-cycle + retry; 62 k = cycle-by-cycle + latch; Hi-Z = off-time + latch | Table 6 |
| 5 | VREF | analog_in | in | -0.3 to 5.75 V abs max, 0-3.6 V operating | ITRIP = VREF / (RIPROPI x AIPROPI) | §6.3, §7.3.4 |
| 6 | IPROPI | analog_out | out | -0.3 to VM + 0.3 V abs max; 3 mA operating | 1000 uA/A (AIPROPI), +-4 % at 0.5-2 A (PWP), +-5 mA at 0.15-0.5 A, +-7.5 mA below; reads the low-side FETs | §6.5 |
| 4 | nFAULT | open_drain | out | -0.3 to 5.75 V abs max, 5 mA | low on OCP, UVLO, CPUV, TSD | §6.1, §6.3 |

Thermal: RθJA 45.9 C/W (PWP), TSD 160-190 C.
