# STM32L151C8T6 — ST ultra-low-power Arm Cortex-M3 MCU, 64 KB flash, 10 KB SRAM, 32 MHz, LQFP48

- datasheet: datasheet.pdf — ST STM32L151x6/8/B, STM32L152x6/8/B, Doc ID 17659, Rev 7, October 2012
- package: LQFP48 (7 x 7 mm)
- supply pin: 24, 36, 48 (VDD); 9 (VDDA)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. VDD 1.65 to 3.6 V (1.8 V min at power-on with BOR enabled); VDDA must be the same voltage as VDD (1.8 V min when the ADC or DAC is used). The `*` row covers every FT (5 V tolerant) GPIO not listed: PA0-PA2, PA6-PA15, PB1-PB15, PC13. Non-FT pins (PA3, PA4, PA5, PB0, PC14, PC15, PH0, PH1, NRST, BOOT0) have their own rows. Pin 1 is VLCD in the symbol: on an STM32L151 (no LCD controller) the datasheet says connect it to VDD (Table 9 note 4, p.40).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| * | FT GPIO | logic_io | io | -0.3 to VDD+4.0 | 5 V tolerant I/O (VIH functional max 5.5 V at VDD 2.0 to 3.6 V); push-pull output 0 to VDD, VOL 0.4 V max at 8 mA, VOH 2.4 V min (VDD 2.7 to 3.6 V); IIO 25 mA abs max per pin; injection +0/-5 mA (no positive injection); pull-up 45 kOhm typ; PA13/PA14 are SWDIO/SWCLK after reset; PB2 is BOOT1 | Table 9 p.36-p.40; Table 11 p.49; Table 12 p.49; Table 42 p.79; Table 43 p.80 |
| 1 | VLCD | power_in | in | -0.3 to 4.0 V | LCD supply on the STM32L152; on this STM32L151 connect to VDD | Table 9 p.36 (note 4 p.40); Table 11 p.49 |
| 24,36,48 | VDD | power_in | in | -0.3 to 4.0 V | digital supply, 1.65 to 3.6 V operating; 80 mA total abs max into VDD/VDDA | Table 9 p.38-p.40; Table 11 p.49; Table 12 p.49; Table 14 p.50 |
| 9 | VDDA | power_in | in | -0.3 to 4.0 V | analog supply, same voltage as VDD; 1.8 V min with ADC or DAC in use | Table 9 p.36; Table 11 p.49; Table 14 p.50 |
| 8 | VSSA | ground | - | 0 V | analog ground | Table 9 p.36 |
| 23,35,47 | VSS | ground | - | 0 V | ground; 80 mA total abs max | Table 9 p.38-p.40; Table 12 p.49 |
| 7 | NRST | logic_io | io | -0.3 to 4.0 V | reset, active low, not FT; open-drain driven low by internal resets, pull-up 45 kOhm typ (30 to 60); VIL 0.8 V max, VIH 1.4 V min; VOL 0.4 V at 2 mA; filtered below 50 ns | Table 9 p.36; Table 11 p.49; Table 45 p.82 |
| 44 | BOOT0 | logic_in | in | -0.3 to 4.0 V | boot memory select, input only, not FT; injection +/-5 mA | Table 9 p.39; Table 11 p.49; Table 12 p.49 |
| 2 | P-C13/RTC/AF1-WKUP2 | logic_io | io | -0.3 to VDD+4.0 | PC13, FT; RTC_TAMP1/RTC_TS/RTC_OUT/WKUP2 | Table 9 p.36; Table 11 p.49 |
| 3 | PC14-OSC32/IN | analog_in | in | -0.3 to 4.0 V | PC14 (not FT) or 32.768 kHz LSE crystal in when LSE is on | Table 9 p.36; Table 11 p.49 |
| 4 | PC15-OSC32/OUT | analog_out | out | -0.3 to 4.0 V | PC15 (not FT) or LSE crystal out when LSE is on | Table 9 p.36; Table 11 p.49 |
| 5 | PH0-OSC/IN | analog_in | in | -0.3 to 4.0 V | PH0 (not FT) or HSE crystal/clock in when HSE is on | Table 9 p.36; Table 11 p.49 |
| 6 | PH1-OSC/OUT | analog_out | out | -0.3 to 4.0 V | PH1 (not FT) or HSE crystal out when HSE is on | Table 9 p.36; Table 11 p.49 |
| 13,14,15,18 | PA3, PA4, PA5, PB0 | logic_io | io | -0.3 to 4.0 V | standard I/O, NOT 5 V tolerant (analog/DAC pins; PA4/PA5 carry DAC_OUT1/2); output 0 to VDD, VIH max VDD+0.3; injection +/-5 mA | Table 9 p.37; Table 11 p.49; Table 12 p.49; Table 42 p.79 |
