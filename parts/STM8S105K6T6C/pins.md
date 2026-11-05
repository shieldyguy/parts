# STM8S105K6T6C — ST 8-bit STM8S access-line MCU, 32 KB flash, 1 KB EEPROM, 16 MHz, LQFP32

- datasheet: datasheet.pdf — ST STM8S105x4/6, DocID14771, Rev 15, September 2015
- package: LQFP32 (7 x 7 mm)
- supply pin: 6 (VDD); 7 (VDDIO); 9 (VDDA)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. VDD/VDDIO 2.95 to 5.5 V; no pin on the LQFP32 is tolerant above VDD+0.3 (the true open-drain PE1/PE2 are not bonded out on this package). The `*` row covers every GPIO not listed: PA1/PA2 (osc), PB0-PB5 (AIN0-AIN5, standard ports), PE5, PF4 (AIN12), PD5-PD7. High-sink (HS) ports PC1-PC7 and PD0-PD4 have their own row.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| * | GPIO | logic_io | io | -0.3 to VDD+0.3 | standard I/O; push-pull output 0 to VDD, VOL 2.0 V max / VOH 2.4 V min at 10 mA (VDD 5 V, 8 pins); IIO 20 mA abs max per pin; injection +/-4 mA; pull-up 55 kOhm typ (30 to 80); VIL 0.3 VDD max, VIH 0.7 VDD min | Table 5 p.26-p.29; Table 15 p.53; Table 16 p.53; Table 37 p.73; Table 38 p.74 |
| 18-25,27,28,29 | PC1-PC7, PD0, PD2, PD3, PD4 | logic_io | io | -0.3 to VDD+0.3 | high-sink (HS) I/O; VOL 0.9 V max at 10 mA, 1.6 V at 20 mA, VOH 3.8 V min at 10 mA (VDD 5 V); IIO 20 mA abs max per pin, 160 mA/200 mA sum limits | Table 5 p.28-p.29; Table 15 p.53; Table 16 p.53; Table 40 p.75 |
| 1 | NRST | logic_io | io | -0.3 to VDD+0.3 | reset, active low, bidirectional; pull-up 55 kOhm typ (30 to 80); VIL 0.3 VDD max, VIH 0.7 VDD min; VOL 0.5 V at 3 mA; filter 75 ns; injection +/-4 mA | Table 5 p.26; Table 15 p.53; Table 16 p.53; Table 41 p.78 |
| 2 | OSCIN/PA1 | analog_in | in | -0.3 to VDD+0.3 | PA1 or HSE crystal/resonator in (1 to 16 MHz) or external clock up to 16 MHz; injection +/-4 mA | Clock controller p.16; Table 5 p.26; Table 15 p.53; Table 16 p.53 |
| 3 | OSCOUT/PA2 | analog_out | out | -0.3 to VDD+0.3 | PA2 or HSE crystal out | Table 5 p.26; Table 15 p.53 |
| 4 | VSS | ground | - | 0 V | digital ground (also the I/O ground on this package); 80 mA abs max out of VSS lines | Table 5 p.26; Table 16 p.53 |
| 5 | VCAP | power_out | out | - | internal 1.8 V regulator output; external capacitor 470 to 3300 nF, ESR 0.3 Ohm max at 1 MHz, ESL 15 nH max; never load or drive it | Table 5 p.26; Table 18 p.54 |
| 6 | VDD | power_in | in | -0.3 to 6.5 V | digital supply, 2.95 to 5.5 V operating; 100 mA abs max into VDD lines | Table 5 p.27; Table 15 p.53; Table 16 p.53; Table 18 p.54 |
| 7 | VDDIO | power_in | in | -0.3 to 6.5 V | I/O supply, 2.95 to 5.5 V, at VDD (within 50 mV) | Table 5 p.27; Table 15 p.53; Table 18 p.54 |
| 9 | VDDA | power_in | in | -0.3 to 6.5 V | analog supply (ADC), at VDD (within 50 mV) | Table 5 p.27; Table 15 p.53 |
| 10 | VSSA | ground | - | 0 V | analog ground | Table 5 p.27 |
| 26 | PD1 (HS)/SWIM | logic_io | io | -0.3 to VDD+0.3 | PD1, high sink, or SWIM single-wire debug (output type O4); keep the SWIM line free for programming | Table 5 p.29; Table 15 p.53; Table 40 p.75 |
