# STM32F030C8T6 — ST Arm Cortex-M0 MCU, 64 KB flash, 8 KB SRAM, 48 MHz, LQFP48

- datasheet: datasheet.pdf — ST STM32F030x4/x6/x8, DocID024849, Rev 1, July 2013
- package: LQFP48 (7 x 7 mm)
- supply pin: 1, 24, 48 (VDD); 9 (VDDA)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. This is the first revision of the sheet; ST's later revisions restate the FT input limit, so check the current sheet before relying on 5 V tolerance near its edge. VDD and VDDA 2.4 to 3.6 V; VDDA must be at or above VDD. The `*` row covers every FT/FTf GPIO not listed (PA8-PA15, PB2-PB15, PF6, PF7; PB6-PB9 are FTf, Fm+ capable); TTa pins (PA0-PA7, PB0, PB1) are NOT 5 V tolerant.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| * | FT/FTf GPIO | logic_io | io | -0.3 to VDD+4.0 | 5 V tolerant I/O; push-pull output swings 0 to VDD, VOL 0.4 V max at 8 mA, VOH VDD-0.4 min at -8 mA (VOL 1.3 V at 20 mA); IIO 25 mA abs max per pin, 80 mA total; injection -5/+0 mA (no positive injection); pull-up/down 40 kOhm typ; VIL 0.3 VDD max, VIH 0.7 VDD min; PA13 SWDIO and PA14 SWCLK are FT and default to SWD after reset | Table 11 p.26-p.30; Table 15 p.38; Table 16 p.39; Table 44 p.57-p.58; Table 45 p.60 |
| 1,24,48 | VDD | power_in | in | -0.3 to 4.0 V | digital supply, 2.4 to 3.6 V operating; 100 mA abs max per VDD pin, 120 mA total; VDD may exceed VDDA by at most 0.4 V | Table 11 p.26, p.27, p.30; Table 15 p.38; Table 16 p.39; Table 18 p.39 |
| 9 | VDDA | power_in | in | -0.3 to 4.0 V | analog supply (ADC, RC oscillators, reset), 2.4 to 3.6 V, equal to or higher than VDD | Table 11 p.26; Table 15 p.38; Table 18 p.39 |
| 8 | VSSA | ground | - | 0 V | analog ground | Table 11 p.26 |
| 23,47 | VSS | ground | - | 0 V | ground; 100 mA abs max per pin | Table 11 p.27, p.30; Table 16 p.39 |
| 7 | NRST | logic_io | io | -0.3 to 4.0 V | reset, active low, open-drain output with internal pull-up 40 kOhm typ (30 to 50); VIL 0.8 V max, VIH 2 V min; filter 100 ns; type RST, not 5 V tolerant (falls under "any other pin" 4.0 V); injection 5 mA | Table 11 p.26; Table 15 p.38; Table 16 p.39; Table 47 p.62 |
| 44 | BOOT0 | logic_in | in | -0.3 to VDD+4.0 | boot memory select (pin type B, rated with the FT pins); VIL 0.3 VDD-0.3 max, VIH 0.2 VDD+0.95 min; injection -5/+0 mA; tie low through a resistor for flash boot | Table 11 p.29; Table 15 p.38; Table 16 p.39; Table 44 p.57-p.58 |
| 2 | PC13 | logic_io | io | -0.3 to 4.0 V | TC I/O (not 5 V tolerant), RTC_TAMP1/RTC_TS/RTC_OUT; on the power switch, sinks 3 mA max, 2 MHz / 30 pF max, never a current source | Table 11 p.26, note 1 p.30; Table 15 p.38 |
| 3 | PC14-OSC32_IN | analog_in | in | -0.3 to 4.0 V | TC I/O or 32.768 kHz LSE crystal in; same power-switch limits as PC13 | Table 11 p.26; Table 15 p.38 |
| 4 | PC15-OSC32_OUT | analog_out | out | -0.3 to 4.0 V | TC I/O or LSE crystal out; same power-switch limits as PC13 | Table 11 p.26; Table 15 p.38 |
| 5 | PF0-OSC_IN | analog_in | in | -0.3 to VDD+4.0 | FT I/O or HSE crystal/clock in (4 to 32 MHz) | Features p.1; Table 11 p.26; Table 15 p.38 |
| 6 | PF1-OSC_OUT | analog_out | out | -0.3 to VDD+4.0 | FT I/O or HSE crystal out | Table 11 p.26; Table 15 p.38 |
| 10-17,18,19 | PA0-PA7, PB0, PB1 | logic_io | io | -0.3 to 4.0 V | TTa I/O wired to the ADC (ADC_IN0-ADC_IN9), NOT 5 V tolerant; output 0 to VDD; injection +/-5 mA (positive above VDDA); VIL 0.3 VDD+0.07 max, VIH 0.445 VDD+0.398 min | Table 11 p.26-p.27; Table 15 p.38; Table 16 p.39; Table 44 p.57-p.58 |
