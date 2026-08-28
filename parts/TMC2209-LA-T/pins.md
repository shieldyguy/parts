# TMC2209-LA-T — 2-phase stepper driver, StallGuard4, single-wire UART

- datasheet: docs/ref/TMC2209_datasheet.pdf (CleanPAP design/2026-08-28-motor-blocks) — Trinamic rev 1.09, 2023-02-16
- package: QFN-28 5x5 0.5 mm, exposed pad = GND
- supply pin: 22,28 (VS); 15 (VCC_IO)
- extracted: 2026-08-28

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 22,28 | VS | power_in | in | 4.75-29 V; 30 V abs max | 100 nF at each pin + >=100 uF low-ESR bulk | §2.2 p.10, §3.1 p.11 |
| 15 | VCC_IO | power_in | in | 3.3-5 V | digital IO supply; 100 nF | §2.2 p.10 |
| 8 | 5VOUT | power_out | out | 5 V | internal regulator; 2.2-4.7 uF to GND, short loop to pad | §2.2 p.9 |
| 4,5 | CPO,CPI | analog | - | - | 22 nF 50 V between them | §2.2 p.9 |
| 6 | VCP | analog | - | - | 100 nF to VS | §2.2 p.9 |
| 3,18,29 | GND, pad | ground | - | - | pad carries driver + analog GND | §2.2 p.10 |
| 21,24 | OA2,OA1 | power_out | out | VS, 2 A RMS | coil A | §2.2 p.10 |
| 1,26 | OB2,OB1 | power_out | out | VS, 2 A RMS | coil B | §2.2 p.10 |
| 23,27 | BRA,BRB | analog | - | - | sense resistor to GND, or GND direct in RDSon mode | §2.2 p.10 |
| 17 | VREF | analog_in | in | 0-2.5 V | current scaling; leave open with external Rsense | §2.2 p.10, §3.1 |
| 2 | ENN | logic_in | in | -0.3 to VCC_IO+0.3 | high = outputs off | §2.2 p.9 |
| 16,19 | STEP,DIR | logic_in | in | -0.3 to VCC_IO+0.3 | DIR has internal pull-down | §2.2 p.10 |
| 9,10 | MS1_AD0,MS2_AD1 | logic_in | in | -0.3 to VCC_IO+0.3 | internal pull-down; UART address 0-3 | §2.2 p.9 |
| 7 | SPREAD | logic_in | in | -0.3 to VCC_IO+0.3 | pull-down; low = StealthChop; may float | §2.2 p.9 |
| 20 | STDBY | logic_in | in | -0.3 to VCC_IO+0.3 | 100k pull-down; may float | §2.2 p.10 |
| 13 | CLK | logic_in | in | -0.3 to VCC_IO+0.3 | tie to GND for internal clock | §2.2 p.9 |
| 14 | PDN_UART | logic_io | io | 0 to VCC_IO | UART, 1 k series from MCU TX; low = standstill power-down | §2.2 p.9, §3.1 |
| 11,12 | DIAG,INDEX | logic_out | out | 0 to VCC_IO | DIAG high on stall or error | §2.2 p.9 |
| 25 | - | nc | - | - | may tie to GND | §2.2 p.10 |
