# NAU88C22YG — Nuvoton 24-bit stereo audio codec with headphone, line and 1 W speaker drivers, I2S, 2-wire/SPI control, QFN-32 5x5

- datasheet: datasheet.pdf — NAU88C22 Datasheet Rev 0.6, June 2016
- package: QFN-32 5 x 5 mm, 0.5 mm pitch, exposed pad; the filed symbol numbers the pad 33
- supply pin: 31 (VDDA), 14 (VDDB), 13 (VDDC), 26 (VDDSPK)
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against pp.1, 3, 5-8, 44-47, 60-62.

Sources: "p.3" = Pin Descriptions; "p.5-7" = electrical characteristics (p.5 inputs, p.6 headphone and
AUX outputs, p.7 MICBIAS and digital I/O levels); "p.8" = Absolute Maximum Ratings and Operating
Conditions; "p.47" = Table 13 control-interface selection (MODE); "p.60-61" = Figure 36,
recommended external components; "p.62" = power-up order and the tie-off buffers.

Supplies: VDDA 2.5-3.6 V, VDDB and VDDC 1.65-3.6 V, with VDDA >= VDDC and VDDB >= VDDC
(p.8 notes 1, 2). VDDSPK 2.5-5.5 V operating, 5.80 V abs max in the default register setting
but only 3.61 V in the optional low-voltage setting: at 5 V on VDDSPK the speaker and AUX
outputs need the 1.5x boost and DCBUFEN (R1 bit 8) set (p.62). Every digital input is held to
its own rail +0.3 V: 5 V logic must not reach this part.

MCLK: 12.288 MHz is 256 fs at 48 kHz, the rate the internal clock (IMCLK) must not exceed;
the fractional PLL also takes 8-33 MHz (p.1, p.44-45). A 12.288 MHz oscillator into pin 11 needs
no PLL at 48 kHz.

Capacitors (Figure 36, p.61): 4.7 uF on each supply and on VREF, 4.7 uF on MICBIAS, 1 uF input
couplers; the library holds 4.7 uF and 1 uF at 50 V. The figure's AC-coupled headphone uses
220 uF polarised output capacitors, which the library cannot supply at 25 V or more (its
electrolytics stop at 100 uF/50 V and 1 mF/25 V); a design that drives a line or a headphone
amplifier from LHP/RHP or AUXOUT does not need them.

Odd in the sheet: the digital I/O table swaps the symbols (p.7: "Input HIGH level VIL 0.7 x
VDDB", "Input LOW level VIH 0.3 x VDDB"); read it as VIH 0.7 x VDDB min, VIL 0.3 x VDDB max.
The pin table stops at 32 and the sheet never names the exposed pad; the library block
codec-nau88c22 ties it to ground.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | LMICP | analog_in | in | VSSA-0.3 to VDDA+0.3 | left mic + (common mode) | p.3; p.8 |
| 2 | LMICN | analog_in | in | VSSA-0.3 to VDDA+0.3 | left mic - | p.3; p.8 |
| 3 | LLIN/GPIO2 | analog_in | in | VSSA-0.3 to VDDA+0.3 | left line in, alternate left mic +, or GPIO2; full scale 1.0 Vrms at 0 dB (scales VDDA/3.3) | p.3; p.5; p.8 |
| 4 | RMICP | analog_in | in | VSSA-0.3 to VDDA+0.3 | right mic + (common mode) | p.3; p.8 |
| 5 | RMICN | analog_in | in | VSSA-0.3 to VDDA+0.3 | right mic - | p.3; p.8 |
| 6 | RLIN/GPIO3 | analog_in | in | VSSA-0.3 to VDDA+0.3 | right line in or GPIO3 (must be GPIO3 in SPI 4-wire mode) | p.3; p.8 |
| 7 | FS | logic_io | io | -0.3 to VDDB+0.3 | I2S frame sync, master or slave; VIH 0.7 x VDDB, VIL 0.3 x VDDB, VOH 0.9 x VDDB at 1 mA | p.3; p.7; p.8 |
| 8 | BCLK | logic_io | io | -0.3 to VDDB+0.3 | I2S bit clock | p.3; p.7; p.8 |
| 9 | ADCOUT | logic_out | out | -0.3 to VDDB+0.3 | I2S ADC data out | p.3; p.7 |
| 10 | DACIN | logic_in | in | -0.3 to VDDB+0.3 | I2S DAC data in | p.3; p.7; p.8 |
| 11 | MCLK | logic_in | in | -0.3 to VDDB+0.3 | master clock in; 12.288 MHz = 256 fs at 48 kHz | p.3; p.8; p.45 |
| 12 | VSSD | ground | - | 0 V | digital ground | p.3; p.8 |
| 13 | VDDC | power_in | in | -0.3 to 3.61 V abs max | digital core, 1.65 to 3.6 V; not above VDDA or VDDB | p.3; p.8 |
| 14 | VDDB | power_in | in | -0.3 to 3.61 V abs max | digital I/O buffer supply, 1.65 to 3.6 V; sets the logic levels | p.3; p.8 |
| 15 | CSB/GPIO1 | logic_io | io | -0.3 to VDDB+0.3 | SPI chip select or GPIO1; in 2-wire mode free for GPIO | p.3; p.8 |
| 16 | SCLK | logic_in | in | -0.3 to VDDB+0.3 | control clock (SPI or 2-wire); open drain in 2-wire, external pull-up needed | p.3; p.8 |
| 17 | SDIO | logic_od | io | -0.3 to VDDB+0.3 | control data (SPI in, or 2-wire data); open drain in 2-wire, external pull-up needed | p.3; p.8 |
| 18 | MODE | logic_in | in | -0.3 to VDDB+0.3 | 0 = 2-wire (I2C) unless R7[8]/R73[8] set; 1 = SPI 3-wire write-only | p.3; p.47 |
| 19 | LAUXIN | analog_in | in | VSSA-0.3 to VDDA+0.3 | left auxiliary in | p.3; p.8 |
| 20 | RAUXIN | analog_in | in | VSSA-0.3 to VDDA+0.3 | right auxiliary in | p.3; p.8 |
| 21 | AUXOUT1 | analog_out | out | 0 to VDDSPK | headphone ground, mono mix or line out; driver on VDDSPK; full scale VDDA/3.3 Vrms into 10k (AUX1BST = 0) | p.3; p.6 |
| 22 | AUXOUT2 | analog_out | out | 0 to VDDSPK | headphone ground or line out; driver on VDDSPK | p.3; p.6 |
| 23 | RSPKOUT | analog_out | out | 0 to VDDSPK | BTL speaker + or right high-current out; 1 W into a speaker at 5 V VDDSPK | p.1; p.3 |
| 24 | VSSSPK | ground | - | 0 V | ground for the speaker and AUX drivers | p.3 |
| 25 | LSPKOUT | analog_out | out | 0 to VDDSPK | BTL speaker - or left high-current out | p.3 |
| 26 | VDDSPK | power_in | in | -0.3 to 5.80 V abs max | speaker/AUX driver supply, 2.5 to 5.5 V; 3.61 V abs max in the low-voltage register setting | p.3; p.8 |
| 27 | VREF | analog_out | out | 0 to VDDA | mid-rail reference decoupling, 4.7 uF to VSSA | p.3; p.61 |
| 28 | VSSA | ground | - | 0 V | analog ground | p.3; p.8 |
| 29 | RHP | analog_out | out | 0 to VDDA | headphone + / right line out; 0 dB full scale VDDA/3.3 Vrms into 32 ohm; mid-rail biased, AC-couple or use AUXOUT as headphone ground | p.3; p.6 |
| 30 | LHP | analog_out | out | 0 to VDDA | headphone - / left line out; as RHP | p.3; p.6 |
| 31 | VDDA | power_in | in | -0.3 to 3.61 V abs max | analog supply, 2.5 to 3.6 V; 4.7 uF to VSSA | p.3; p.8; p.61 |
| 32 | MICBIAS | analog_out | out | 0 to VDDA | mic bias 0.50-0.90 x VDDA by register, 3 mA; 4.7 uF | p.3; p.7; p.61 |
| 33 | EP | ground | - | 0 V | exposed pad; the sheet does not name it; tie to ground | p.3 |
