# STM32F103C8T6 — ST Arm Cortex-M3 MCU, 72 MHz, 64 KB flash, 20 KB SRAM, LQFP-48

- datasheet: datasheet.pdf — ST STM32F103x8/xB, DS5319 Rev 18, March 2022
- package: LQFP-48 (7 x 7 mm)
- supply pin: 24 (VDD), 9 (VDDA)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.
I/O class per pin is Table 5's LQFP48 column (FT = 5 V tolerant). Datasheet quirk: Table 9 allows BOOT0 0 to 5.5 V operating while Table 6 gives any non-FT pin a 4.0 V abs max; the abs max is used below.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VBAT | power_in | in | -0.3 to 4.0 | backup domain supply, 1.8 to 3.6 V operating; tie to VDD if no battery | §3 Table 5 p.28; §5.2 Table 6 p.37; §5.3.1 Table 9 p.38 |
| 2 | PC13-TAMPER-RTC | logic_io | io | -0.3 to 4.0 | non-FT I/O on the backup power switch: sink/source 3 mA max, 2 MHz max, 30 pF, never a current source (no LED drive) | Table 5 p.28 and note 5 p.33; Table 6 p.37; §5.3.13 p.64 |
| 3 | PC14-OSC32_IN | logic_io | io | -0.3 to 4.0 | LSE 32.768 kHz crystal in, or I/O with the PC13 limits (3 mA) | Table 5 p.28 and note 5 p.33; Table 6 p.37 |
| 4 | PC15-OSC32_OUT | logic_io | io | -0.3 to 4.0 | LSE crystal out, or I/O with the PC13 limits (3 mA) | Table 5 p.28 and note 5 p.33; Table 6 p.37 |
| 5 | PD0-OSC_IN | analog_in | in | -0.3 to 4.0 | HSE crystal/clock in (4-16 MHz) after reset, remappable to PD0; non-FT | Table 5 p.28 and note 7 p.33; Table 6 p.37; §5.3.6 Table 22 p.52 |
| 6 | PD1-OSC_OUT | analog_out | out | 0 to VDD | HSE crystal out after reset, remappable to PD1; non-FT, abs max -0.3 to 4.0 V | Table 5 p.28 and note 7 p.33; Table 6 p.37 |
| 7 | NRST | logic_io | io | -0.3 to 4.0 | reset, active low, bidirectional (internal reset drives it low); weak pull-up RPU 30-50 k; VIL 0.8 V max | Table 5 p.28; Table 6 p.37; §5.3.14 Table 38 p.66 |
| 8 | VSSA | ground | - | 0 V (reference) | analog ground, same potential as VSS; ground variations 50 mV max | Table 5 p.28; Table 6 p.37 |
| 9 | VDDA | power_in | in | -0.3 to 4.0 | analog supply, same potential as VDD; 2.0 to 3.6 V (2.4 V min with ADC in use); VREF+ is internally connected to VDDA in LQFP packages | Table 5 p.28; Table 6 p.37; Table 9 p.38; ADC characteristics note 3 p.74 |
| 10-17 | PA0-WKUP, PA1-PA7 | logic_io | io | -0.3 to 4.0 | non-FT I/O with ADC12_IN0-IN7 (PA0 also WKUP); as ADC input VAIN 0 to VREF+ (VDDA); outputs swing 0 to VDD, VOL 0.4 V / VOH VDD-0.4 V at 8 mA; IIO 25 mA abs max; injection ±5 mA | Table 5 p.29; Table 6-7 p.37; §5.3.13 Table 36 p.64; ADC characteristics p.74 |
| 18,19 | PB0,PB1 | logic_io | io | -0.3 to 4.0 | non-FT I/O with ADC12_IN8, IN9; as PA0-PA7 | Table 5 p.29; Table 6-7 p.37; Table 36 p.64 |
| 20 | PB2 | logic_io | io | -0.3 to VDD+4.0 | FT I/O, also BOOT1 (sampled at reset); injection -5/+0 mA (no positive injection on FT pins) | Table 5 p.30; Table 6-7 p.37 |
| 21,22,25-28 | PB10,PB11,PB12-PB15 | logic_io | io | -0.3 to VDD+4.0 | FT I/O; VIN 5.5 V max operating at VDD over 2 V; outputs 0 to VDD, VOL 0.4 V / VOH VDD-0.4 V at 8 mA; IIO 25 mA abs max; pull-up/down 30-50 k | Table 5 p.30; Table 6-7 p.37; Table 9 p.38; Table 35 p.61; Table 36 p.64 |
| 23,35,47 | VSS_1,VSS_2,VSS_3 | ground | - | 0 V (reference) | ground; IVSS 150 mA total | Table 5 p.30-32; Table 7 p.37 |
| 24,36,48 | VDD_1,VDD_2,VDD_3 | power_in | in | -0.3 to 4.0 | main supply, 2.0 to 3.6 V; IVDD 150 mA total; variation between VDD pins 50 mV max | Table 5 p.30-32; Table 6-7 p.37; Table 9 p.38 |
| 29-33 | PA8-PA12 | logic_io | io | -0.3 to VDD+4.0 | FT I/O (PA11/PA12 are USB DM/DP); as pins 21-28 | Table 5 p.31; Table 6-7 p.37; Table 36 p.64 |
| 34,37,38 | PA13,PA14,PA15 | logic_io | io | -0.3 to VDD+4.0 | FT I/O; JTMS/SWDIO, JTCK/SWCLK, JTDI after reset | Table 5 p.31; Table 6-7 p.37 |
| 39,40 | PB3,PB4 | logic_io | io | -0.3 to VDD+4.0 | FT I/O; JTDO, JNTRST after reset | Table 5 p.32; Table 6-7 p.37 |
| 41 | PB5 | logic_io | io | -0.3 to 4.0 | non-FT I/O (the one non-FT pin on port B above PB1); I2C1_SMBA, SPI1_MOSI remap | Table 5 p.32; Table 6-7 p.37 |
| 42,43,45,46 | PB6,PB7,PB8,PB9 | logic_io | io | -0.3 to VDD+4.0 | FT I/O (I2C1, USART1, TIM4, CAN remap) | Table 5 p.32; Table 6-7 p.37 |
| 44 | BOOT0 | logic_in | in | -0.3 to 4.0 | boot mode select, sampled at reset; non-FT per Table 6 (Table 9 lists 0 to 5.5 V operating) | Table 5 p.32; Table 6 p.37; Table 9 p.38 |
