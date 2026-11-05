# STM8S003F3P6TR — ST STM8S value-line 8-bit MCU, 16 MHz, 8 KB flash, 2.95 to 5.5 V, TSSOP-20

- datasheet: datasheet.pdf — ST STM8S003F3/K3, DocID018576 Rev 9, May 2017
- package: TSSOP-20
- supply pin: 9 (VDD)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.
Pin numbers are Table 6's TSSOP20 column. The `*` row covers the general push-pull I/O (pins 1, 10, 13, 15-18) not listed explicitly.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| * | general I/O (PD4, PA3, PC3, PC5-PC7, PD1/SWIM) | logic_io | io | -0.3 to VDD+0.3 | push-pull/OD I/O with optional weak pull-up (30-80 k); outputs swing 0 to VDD; VIL 0.3 VDD, VIH 0.7 VDD; IIO ±20 mA abs max per pin, IVDD 100 mA / IVSS 80 mA total; injection ±4 mA per pin; HS pins VOL 1.5 V max at 20 mA, VDD 5 V; PD1 is the SWIM debug pin | §5.2 Table 6 p.27-28; §9.2 Table 16 p.47; Table 17 p.48; Table 38 p.66; Table 41 p.69 |
| 2,3 | PD5/AIN5, PD6/AIN6 | logic_io | io | -0.3 to VDD+0.3 | HS I/O with ADC inputs AIN5/AIN6 (and UART1_TX/RX); VAIN VSS to VDD; avoid negative injection on analog pins | Table 6 p.27; Table 16 p.47; Table 17 note 4 p.48; Table 45 p.82 |
| 4 | NRST | logic_io | io | -0.3 to VDD+0.3 | reset, active low; internal pull-up RPU 30-80 k; VIL 0.3 VDD max; injection ±4 mA | Table 6 p.27; Table 16 p.47; Table 17 p.48; Table 42 p.75 |
| 5 | PA1/OSCIN | logic_io | io | -0.3 to VDD+0.3 | HSE resonator/crystal in, or port A1; injection on OSCIN ±4 mA | Table 6 p.27; Table 16 p.47; Table 17 p.48 |
| 6 | PA2/OSCOUT | logic_io | io | -0.3 to VDD+0.3 | HSE resonator/crystal out, or port A2 | Table 6 p.27; Table 16 p.47 |
| 7 | VSS | ground | - | 0 V (reference) | digital ground | Table 6 p.27 |
| 8 | VCAP | power_out | out | 0 to 1.8 | 1.8 V internal regulator capacitor; CEXT 470-3300 nF, ESR 0.3 ohm max; do not load | Table 6 p.27; §9.3 Table 19 p.49 |
| 9 | VDD | power_in | in | -0.3 to 6.5 | digital supply, 2.95 to 5.5 V operating; IVDD 100 mA total; PD 238 mW (TSSOP20) | Table 6 p.27; Table 16 p.47; Table 17 p.48; Table 19 p.49 |
| 11 | PB5/I2C_SDA | logic_od | io | -0.3 to 6.5 | true open drain (no P-buffer, no diode to VDD): 6.5 V abs max regardless of VDD, no positive injection; VOL 2 V max at 20 mA, VDD 5 V | Table 6 p.27; Fig. 4 note 2 p.25; Table 16 p.47; Table 40 p.68 |
| 12 | PB4/I2C_SCL | logic_od | io | -0.3 to 6.5 | true open drain, as pin 11 | Table 6 p.27; Table 16 p.47; Table 40 p.68 |
| 14 | PC4/AIN2 | logic_io | io | -0.3 to VDD+0.3 | HS I/O with ADC AIN2 (TIM1_CH4, CLK_CCO); VAIN VSS to VDD | Table 6 p.28; Table 16 p.47; Table 45 p.82 |
| 19,20 | PD2/AIN3, PD3/AIN4 | logic_io | io | -0.3 to VDD+0.3 | HS I/O with ADC AIN3/AIN4 (PD3 also TIM2_CH2, ADC_ETR); VAIN VSS to VDD | Table 6 p.28; Table 16 p.47; Table 45 p.82 |
