# STM32G0B1RET6 — Arm Cortex-M0+ 64 MHz MCU, 512 Kbyte flash, 144 Kbyte RAM, LQFP64

- datasheet: datasheet.pdf — ST DS13560 Rev 6, February 2026. One datasheet, STM32G0B1xB/xC/xE,
  covering the 32/48/52/64/80/100-pin packages together. Copied from a local file already on this
  machine (`Contract/Tesel/stm32g0b1cc.pdf`); its PDF title metadata and every page footer read
  "DS13560 Rev 6", and it carries an "LQFP64 - GP" pin-number column, so the pin numbers below were
  read out of this document rather than inferred from the family.
- package: LQFP64, 64-pin, 10 x 10 mm body, 0.5 mm pitch (§6.7 p.143, "a 64-pin, 10 x 10 mm
  low-profile quad flat package"). Filed footprint: LQFP-64_L10.0-W10.0-P0.50-LS12.0-BL.
- supply pin: 8 (VDD/VDDA), 6 (VBAT), 7 (VREF+); ground 9 (VSS/VSSA)
- extracted: 2026-09-15

## Which column of Table 12 this is

Order code decode, §7 p.161: `R` = 64 pins, `E` = 512 Kbyte flash, `T` = LQFP, `6` = -40 to 85 °C.
The trailing `N` that marks the "N product version" is absent, so this part is the **GP** version and
the **LQFP64 - GP** column of Table 12 is the one that applies. Every pin number below comes from that
column and was cross-checked pin by pin against Figure 8 (STM32G0B1RxT LQFP64 pinout, p.41), which
draws the GP and N variants separately — they differ at pins 40/41 (GP: PD8/PD9; N: VSS/VDDIO2). This
part has PD8/PD9 there, and so does the filed symbol.

**There is no VDDIO2 pin on this package.** §3.7.1 p.17: "On packages without VDDIO2 pin, VDDUSB and
VDDIO2 are internally connected with VDD." That is why the `_s` pins below are given a VDD-referenced
limit — the datasheet writes VDDIO2 in Table 21, and on this package that rail *is* VDD.

## I/O structure codes, and what each one changes

Table 11 p.46 defines the codes; Table 21 p.66 and Table 24 pp.67-68 turn them into numbers. The
structure code for each pin is in its row below.

- `FT` — 5 V tolerant. Abs max -0.3 to VDD+4.0 V; operating input -0.3 to Min(VDD+3.6, 5.5) V.
  Above 4 V the pin's internal pull-up/pull-down **must be disabled** (T21 note 2 p.66).
- `TT` — 3.6 V tolerant only. Abs max -0.3 to 4.0 V (the "any other pin" row of T21); operating
  input -0.3 to VDDA+0.3 V. On this part only **PA5 (pin 22) and PA4 (pin 21)** are TT. A 5 V signal
  on either is a defect.
- `_c` — USB Type-C PD capable. Abs max -0.3 to **5.5 V**, operating input -0.3 to 5.0 V, and its
  output drive is specified at 2 mA rather than 8 mA (T57 p.96).
- `_s` — supplied from VDDIO2. No VDDIO2 pin here, so VDD. Abs max -0.3 to VDD+4.0 V. `FT_cs` is
  governed by the `_c` row, not the `_s` row (T21 p.66 spells that exception out).
- `_a` — analog switch function. **While the pin is used by an analog peripheral such as the ADC,
  max VIN drops to 4.0 V** (T21 note 3 p.66) — the 5 V tolerance does not survive analog use.
- `_f` — Fm+ capable: 20 mA sink instead of 15 mA (T22 p.67).
- `_d` — USB Type-C PD dead-battery function. See the dead-battery note below.
- `_e` — switchable diode to VDDIOx. `_u` — USB function.
- `RST` — reset pin with embedded weak pull-up, 25/40/55 kΩ min/typ/max (T60 p.98).

## Per-pin rules a netlist review has to carry

- **Dead-battery pull-downs (T12 note 4 p.55).** On reset a pull-down resistor **might be present on
  PA8 (36), PB15 (35), PD0 (50) or PD2 (52)**, depending on the voltage level on PA9 (37), PA10 (42),
  PD1 (51) and PD3 (53) respectively. Disabling it means strobing the UCPDx_STROBE bits in
  SYSCFG_CFGR1 during start-up. Anything on those four pins that cannot tolerate a pull-down from
  reset until firmware runs is a defect.
- **PC13 (3), PC14 (4), PC15 (5) are supplied through the RTC power switch (T12 note 1 p.55).** The
  switch provides 3 mA total. In output mode: speed must not exceed 2 MHz with at most 30 pF of load,
  and **these pins can sink but not source** — no LED to ground driven high, no pull-up on a rail
  they are meant to drive. T57 note 2 p.96 repeats the 3 mA ceiling for the sum of currents sourced.
- **PF2-NRST (12) is not 5 V tolerant while it is the reset pin.** T12 note 3 p.55: the structure is
  RST when the pin is configured as reset (input or input/output), FT only when it is configured as a
  GPIO. As RST it falls under the "any other pin" abs-max row, -0.3 to 4.0 V, operating input -0.3 to
  VDD+0.3 V (T24 p.68). It carries a permanent 25-55 kΩ pull-up (T60 p.98) and filters pulses shorter
  than 70 ns; 350 ns is guaranteed not filtered.
- **PA13 (45) and PA14 (46) come out of reset as SWDIO/SWCLK (T12 note 6 p.55)**, with an internal
  pull-up active on PA13 and an internal pull-down active on PA14. PA14 is also BOOT0.
- **PA11/PA12 can be remapped (T12 note 5 p.55).** Pins 43/44 are PA11/PA12 by default and can be
  remapped to PA9/PA10 through SYSCFG_CFGR1 — which is why the datasheet and the filed symbol both
  name them `PA11[PA9]` and `PA12[PA10]`.
- **Current ceilings (T22 pp.66-67).** 15 mA sunk or sourced by any one I/O (20 mA sunk on an `_f`
  pin); 80 mA summed across all I/Os in each direction; 100 mA into VDD/VDDA and 100 mA out of
  VSS/VSSA. Negative injection on an I/O is limited to -5 mA, 25 mA summed; positive injection is not
  possible on FT pins and is 0 on TT_a.
- **Outputs (T57 p.96).** Push-pull CMOS, 0 to VDD: VOL ≤ 0.4 V at 8 mA (2 mA on an `_c` pin),
  VOH ≥ VDD-0.4 V at VDD ≥ 2.7 V. Inputs (T55 p.93): VIL ≤ 0.3 x VDD, VIH ≥ 0.7 x VDD, 200 mV
  hysteresis, weak pull-up/pull-down 25/40/55 kΩ.
- **Storage and junction (T23 p.67).** TSTG -65 to +150 °C, TJ max 150 °C. Suffix 6 operating:
  TA -40 to 85 °C, TJ -40 to 105 °C (T24 p.68).

## Source keys

- `T12 p.NN` = Table 12, Pin assignment and description, §4 Pinouts, pin description and alternate
  functions, pp.47-55 — the LQFP64-GP pin number, pin type and I/O structure columns. The page given
  on each row is the page that pin's row is printed on.
- `T12 n4 p.55` = footnote 4 under Table 12, p.55 (likewise n1, n2, n3, n5, n6).
- `T11 p.46` = Table 11, Terms and symbols used in Pin assignment and description table, §4 p.46.
- `Fig.8 p.41` = Figure 8, STM32G0B1RxT LQFP64 pinout, §4 p.41 (GP variant).
- `T21 p.66` = Table 21, Voltage characteristics, §5.2 Absolute maximum ratings, p.66.
- `T22 pp.66-67` = Table 22, Current characteristics, §5.2, pp.66-67.
- `T23 p.67` = Table 23, Thermal characteristics, §5.2, p.67.
- `T24 pp.67-68` = Table 24, General operating conditions, §5.3.1, pp.67-68.
- `T55 p.93` = Table 55, I/O static characteristics, §5.3.14 I/O port characteristics, p.93.
- `T57 p.96` = Table 57, Output voltage characteristics, §5.3.14, p.96.
- `T60 p.98` = Table 60, NRST pin characteristics, §5.3.15 NRST input characteristics, p.98.
- `§3.7.1 p.17` = Power supply schemes, §3.7.1, p.17 — the VDD/VDDA/VDDIO2/VBAT/VREF+ ranges.
- `§6.7 p.143` = LQFP64 package information, §6.7, p.143.
- `§7 p.161` = Ordering information, §7, p.161.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | PC11 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant | T12 p.47; T21 p.66; T57 p.96 |
| 2 | PC12 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant | T12 p.47; T21 p.66; T57 p.96 |
| 3 | PC13 | logic_io | io | 0 to VDD out, sink only, 3 mA total across pins 3-5; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant. Fed through the RTC power switch: sink not source, ≤2 MHz, ≤30 pF. Additional functions TAMP_IN1, RTC_TS, RTC_OUT1, WKUP2; function after RTC-domain power-up depends on RTC registers, which system reset does not clear | T12 p.47 + n1,n2 p.55; T21 p.66; T57 n2 p.96 |
| 4 | PC14-OSC32_IN | logic_io | io | 0 to VDD out, sink only, 3 mA total across pins 3-5; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant. Same power-switch limit as PC13. Additional function OSC32_IN (LSE crystal in) | T12 p.47 + n1,n2 p.55; T21 p.66; T57 n2 p.96 |
| 5 | PC15-OSC32_OUT | logic_io | io | 0 to VDD out, sink only, 3 mA total across pins 3-5; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant. Same power-switch limit as PC13. Additional function OSC32_OUT (LSE crystal out) | T12 p.47 + n1,n2 p.55; T21 p.66; T57 n2 p.96 |
| 6 | VBAT | power_in | in | 1.55 to 3.6 V operating; -0.3 to 4.0 V abs max | Backup supply for RTC, TAMP, the 32.768 kHz LSE and the backup registers when VDD is absent, reached through a power switch | T12 p.47; T21 p.66; T24 p.67; §3.7.1 p.17 |
| 7 | VREF+ | power_in | in | 2.0 V to VDD operating; -0.3 to VDD+0.4 V abs max, 4.0 V ceiling | ADC/DAC reference input, or the VREFBUF output when that buffer is enabled (additional function VREFBUF_OUT). When VDDA < 2 V it must equal VDDA; may be grounded when no analog peripheral is using it. VREFBUF at 2.048 V needs VDDA ≥ 2.4 V, at 2.5 V needs VDDA ≥ 2.8 V | T12 p.47; T21 p.66; §3.7.1 p.17 |
| 8 | VDD/VDDA | power_in | in | 1.7 to 3.6 V operating; -0.3 to 4.0 V abs max | One pin carries the digital and the analog supply on this package — they cannot be separated here. VDDA floor by peripheral: 1.62 V ADC/COMP, 1.8 V DAC, 2.4 V VREFBUF. VDDIO2 and VDDUSB have no pin on this package and are internally tied to VDD. 100 mA max into this pin | T12 p.47; T21/T22 pp.66-67; T24 p.67; §3.7.1 p.17 |
| 9 | VSS/VSSA | ground | - | 0 V reference | One pin carries digital and analog ground. 100 mA max out | T12 p.47; T22 p.66 |
| 10 | PF0-OSC_IN | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant. Additional function OSC_IN (HSE crystal in) | T12 p.47; T21 p.66; T57 p.96 |
| 11 | PF1-OSC_OUT | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant. Additional function OSC_OUT (HSE crystal out) | T12 p.48; T21 p.66; T57 p.96 |
| 12 | PF2-NRST | logic_od | io | 0 to VDD out; -0.3 to 4.0 V abs max as reset; -0.3 to VDD+4.0 V abs max as gpio | RST structure while configured as reset — **not 5 V tolerant in that mode**, operating input -0.3 to VDD+0.3 V, permanent weak pull-up 25/40/55 kΩ, pulses under 70 ns filtered, 350 ns guaranteed not filtered. FT structure only when configured as a GPIO | T12 p.48 + n3 p.55; T21 p.66; T24 p.68; T60 p.98 |
| 13 | PC0 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_a, 5 V tolerant — but 4.0 V max while used by an analog peripheral. Additional function COMP3_INM7 | T12 p.48; T21 p.66 + n3; T57 p.96 |
| 14 | PC1 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_a, 5 V tolerant — 4.0 V max in analog use. Additional function COMP3_INP1 | T12 p.48; T21 p.66 + n3; T57 p.96 |
| 15 | PC2 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant | T12 p.48; T21 p.66; T57 p.96 |
| 16 | PC3 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant | T12 p.48; T21 p.66; T57 p.96 |
| 17 | PA0 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_a, 5 V tolerant — 4.0 V max in analog use. Additional functions TAMP_IN2, WKUP1 | T12 p.48; T21 p.66 + n3; T57 p.96 |
| 18 | PA1 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_ea, 5 V tolerant — 4.0 V max in analog use; switchable diode to VDD. Additional functions COMP1_INP2, ADC_IN1 | T12 p.48; T21 p.66 + n3; T57 p.96 |
| 19 | PA2 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_a, 5 V tolerant — 4.0 V max in analog use. Additional functions COMP2_INM8, ADC_IN2, WKUP4, LSCO | T12 p.48; T21 p.66 + n3; T57 p.96 |
| 20 | PA3 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_ea, 5 V tolerant — 4.0 V max in analog use. Additional functions COMP2_INP2, ADC_IN3 | T12 p.49; T21 p.66 + n3; T57 p.96 |
| 21 | PA4 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TT_a — 3.6 V tolerant, not 5 V tolerant.** Operating input -0.3 to VDDA+0.3 V; current injection limited to -5 mA negative, 0 positive. Additional functions ADC_IN4, DAC1_OUT1, RTC_OUT2 | T12 p.49; T11 p.46; T21 p.66; T22 p.67; T24 p.68 |
| 22 | PA5 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TT_ea — 3.6 V tolerant, not 5 V tolerant.** Operating input -0.3 to VDDA+0.3 V; injection -5 mA negative, 0 positive; switchable diode to VDD. Additional functions ADC_IN5, DAC1_OUT2 | T12 p.49; T11 p.46; T21 p.66; T22 p.67; T24 p.68 |
| 23 | PA6 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_ea, 5 V tolerant — 4.0 V max in analog use. Additional function ADC_IN6 | T12 p.49; T21 p.66 + n3; T57 p.96 |
| 24 | PA7 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_a, 5 V tolerant — 4.0 V max in analog use. Additional function ADC_IN7 | T12 p.49; T21 p.66 + n3; T57 p.96 |
| 25 | PC4 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_a, 5 V tolerant — 4.0 V max in analog use. Additional functions COMP1_INM7, ADC_IN17 | T12 p.49; T21 p.66 + n3; T57 p.96 |
| 26 | PC5 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_a, 5 V tolerant — 4.0 V max in analog use. Additional functions COMP1_INP0, ADC_IN18, WKUP5 | T12 p.49; T21 p.66 + n3; T57 p.96 |
| 27 | PB0 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_ea, 5 V tolerant — 4.0 V max in analog use. Additional functions COMP3_INP0, ADC_IN8 | T12 p.50; T21 p.66 + n3; T57 p.96 |
| 28 | PB1 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_ea, 5 V tolerant — 4.0 V max in analog use. Additional functions COMP1_INM6, ADC_IN9 | T12 p.50; T21 p.66 + n3; T57 p.96 |
| 29 | PB2 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_ea, 5 V tolerant — 4.0 V max in analog use; switchable diode to VDD | T12 p.50; T21 p.66 + n3; T57 p.96 |
| 30 | PB10 | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_fa, 5 V tolerant — 4.0 V max in analog use; Fm+ capable. Additional function ADC_IN11 | T12 p.51; T21 p.66 + n3; T22 p.67; T57 p.96 |
| 31 | PB11 | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_fa, 5 V tolerant — 4.0 V max in analog use; Fm+ capable. Additional function ADC_IN15 | T12 p.51; T21 p.66 + n3; T22 p.67; T57 p.96 |
| 32 | PB12 | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_fa, 5 V tolerant — 4.0 V max in analog use; Fm+ capable. Additional function ADC_IN16 | T12 p.51; T21 p.66 + n3; T22 p.67; T57 p.96 |
| 33 | PB13 | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_fs, 5 V tolerant; Fm+ capable. `_s` = supplied from VDDIO2, which is internally VDD on this package | T12 p.51; T21 p.66; T22 p.67; §3.7.1 p.17 |
| 34 | PB14 | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_fs, 5 V tolerant; Fm+ capable; VDDIO2-supplied, tied to VDD here | T12 p.51; T21 p.66; T22 p.67; §3.7.1 p.17 |
| 35 | PB15 | logic_io | io | 0 to VDD out, 2 mA drive spec; -0.3 to 5.5 V abs max | FT_fcs — Type-C PD capable, so **5.5 V abs max / 5.0 V operating**, the highest on the part. **A dead-battery pull-down may be present here on reset**, depending on the level on PA10 (pin 42). Additional functions UCPD1_CC2, RTC_REFIN | T12 p.51 + n4 p.55; T21 p.66; T24 p.68; T57 p.96 |
| 36 | PA8 | logic_io | io | 0 to VDD out, 2 mA drive spec; -0.3 to 5.5 V abs max | FT_fcs — Type-C PD capable, 5.5 V abs max / 5.0 V operating. **A dead-battery pull-down may be present here on reset**, depending on the level on PA9 (pin 37). Additional function UCPD1_CC1 | T12 p.51 + n4 p.55; T21 p.66; T24 p.68; T57 p.96 |
| 37 | PA9 | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_fds — dead-battery pin: **its level at reset decides whether PA8 (pin 36) gets a pull-down**. Fm+ capable; VDDIO2-supplied, tied to VDD here. Additional function UCPD1_DBCC1. Can be remapped onto pin 43 | T12 p.51 + n4,n5 p.55; T21 p.66; T22 p.67 |
| 38 | PC6 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_s, 5 V tolerant; VDDIO2-supplied, tied to VDD here | T12 p.51; T21 p.66; §3.7.1 p.17 |
| 39 | PC7 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_s, 5 V tolerant; VDDIO2-supplied, tied to VDD here | T12 p.51; T21 p.66; §3.7.1 p.17 |
| 40 | PD8 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_s, 5 V tolerant; VDDIO2-supplied, tied to VDD here. This pin is VSS on the N version of the package — confirm the part is the GP version before trusting it | T12 p.52; Fig.8 p.41; T21 p.66 |
| 41 | PD9 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_s, 5 V tolerant; VDDIO2-supplied, tied to VDD here. This pin is VDDIO2 on the N version of the package | T12 p.52; Fig.8 p.41; T21 p.66 |
| 42 | PA10 | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_fds — dead-battery pin: **its level at reset decides whether PB15 (pin 35) gets a pull-down**. Fm+ capable. Additional function UCPD1_DBCC2. Can be remapped onto pin 44 | T12 p.52 + n4,n5 p.55; T21 p.66; T22 p.67 |
| 43 | PA11[PA9] | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_fus — USB function, additional function USB_DM. Fm+ capable; VDDIO2-supplied, tied to VDD here. PA9 can be remapped here through SYSCFG_CFGR1 | T12 p.52 + n5 p.55; T21 p.66; T22 p.67 |
| 44 | PA12[PA10] | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_fus — USB function, additional function USB_DP. Fm+ capable; VDDIO2-supplied, tied to VDD here. PA10 can be remapped here | T12 p.52 + n5 p.55; T21 p.66; T22 p.67 |
| 45 | PA13 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_es, 5 V tolerant; switchable diode to VDD. **Comes out of reset as SWDIO with its internal pull-up active** | T12 p.53 + n6 p.55; T21 p.66; T57 p.96 |
| 46 | PA14-BOOT0 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_s, 5 V tolerant. **Comes out of reset as SWCLK with its internal pull-down active**; also the BOOT0 strap. No separate abs-max row — it is an ordinary FT pin here, unlike the dedicated BOOT0 pins on some ST parts | T12 p.53 + n6 p.55; T21 p.66; T57 p.96 |
| 47 | PA15 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_s, 5 V tolerant; VDDIO2-supplied, tied to VDD here | T12 p.53; T21 p.66; §3.7.1 p.17 |
| 48 | PC8 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_s, 5 V tolerant; VDDIO2-supplied, tied to VDD here | T12 p.53; T21 p.66; §3.7.1 p.17 |
| 49 | PC9 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_s, 5 V tolerant; VDDIO2-supplied, tied to VDD here | T12 p.53; T21 p.66; §3.7.1 p.17 |
| 50 | PD0 | logic_io | io | 0 to VDD out, 2 mA drive spec; -0.3 to 5.5 V abs max | FT_cs — Type-C PD capable, 5.5 V abs max / 5.0 V operating. **A dead-battery pull-down may be present here on reset**, depending on the level on PD1 (pin 51). Additional function UCPD2_CC1 | T12 p.53 + n4 p.55; T21 p.66; T24 p.68; T57 p.96 |
| 51 | PD1 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_ds — dead-battery pin: **its level at reset decides whether PD0 (pin 50) gets a pull-down**. Additional function UCPD2_DBCC1 | T12 p.53 + n4 p.55; T21 p.66 |
| 52 | PD2 | logic_io | io | 0 to VDD out, 2 mA drive spec; -0.3 to 5.5 V abs max | FT_cs — Type-C PD capable, 5.5 V abs max / 5.0 V operating. **A dead-battery pull-down may be present here on reset**, depending on the level on PD3 (pin 53). Additional function UCPD2_CC2 | T12 p.53 + n4 p.55; T21 p.66; T24 p.68; T57 p.96 |
| 53 | PD3 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_ds — dead-battery pin: **its level at reset decides whether PD2 (pin 52) gets a pull-down**. Additional function UCPD2_DBCC2 | T12 p.53 + n4 p.55; T21 p.66 |
| 54 | PD4 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_s, 5 V tolerant; VDDIO2-supplied, tied to VDD here | T12 p.53; T21 p.66; §3.7.1 p.17 |
| 55 | PD5 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant | T12 p.53; T21 p.66; T57 p.96 |
| 56 | PD6 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant | T12 p.53; T21 p.66; T57 p.96 |
| 57 | PB3 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_a, 5 V tolerant — 4.0 V max in analog use. Additional function COMP2_INM6 | T12 p.54; T21 p.66 + n3; T57 p.96 |
| 58 | PB4 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT_a, 5 V tolerant — 4.0 V max in analog use. Additional function COMP2_INP0 | T12 p.54; T21 p.66 + n3; T57 p.96 |
| 59 | PB5 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant. Additional function WKUP6 | T12 p.54; T21 p.66; T57 p.96 |
| 60 | PB6 | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_fa, 5 V tolerant — 4.0 V max in analog use; Fm+ capable. Additional function COMP2_INP1 | T12 p.55; T21 p.66 + n3; T22 p.67 |
| 61 | PB7 | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_fa, 5 V tolerant — 4.0 V max in analog use; Fm+ capable. Additional functions COMP2_INM7, PVD_IN | T12 p.55; T21 p.66 + n3; T22 p.67 |
| 62 | PB8 | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_f, 5 V tolerant; Fm+ capable | T12 p.55; T21 p.66; T22 p.67 |
| 63 | PB9 | logic_io | io | 0 to VDD out, 20 mA sink; -0.3 to VDD+4.0 V abs max | FT_f, 5 V tolerant; Fm+ capable | T12 p.55; T21 p.66; T22 p.67 |
| 64 | PC10 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant | T12 p.47; T21 p.66; T57 p.96 |
