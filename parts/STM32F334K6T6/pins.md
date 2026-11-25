# STM32F334K6T6 — Arm Cortex-M4 72 MHz MCU with FPU and HRTIM, 32 Kbyte flash, LQFP32

- datasheet: ST DocID025409 Rev 6, May 2017 (DS9994), LCSC's mirror of C106757
  (https://www.lcsc.com/datasheet/lcsc_datasheet_2304140030_STMicroelectronics-STM32F334K6T6_C106757.pdf);
  the PDF is not in this folder. Pin numbers, names and alternate functions agree with ST's CubeMX
  database (STM32F334K(4-6-8)Tx.xml, read 2026-11-25). One datasheet, STM32F334x4/x6/x8,
  covering the LQFP32, LQFP48, LQFP64 and WLCSP49 packages together. Every page footer reads
  "DocID025409 Rev 6"; the revision history (Table 82 p.120) ends at Rev 6. Table 13 carries a separate
  LQFP32 pin-number column, so the pin numbers below were read out of that column, not inferred from
  the family.
- package: LQFP32, 32-pin, 7 x 7 mm body, 0.8 mm pitch (§7.2 p.104, "a 32-pin, 7 x 7mm low-profile
  quad flat package"; pitch from Table 80 p.117). Filed footprint: LQFP-32_L7.0-W7.0-P0.80-LS9.0-BL.
  LCSC C106757.
- supply pin: 1, 17 (VDD); 5 (VDDA/VREF+); ground 16, 32 (VSS)
- extracted: 2026-09-25

## Which part and column this is

Order code decode, Table 81 p.119: `K` = 32 pins, `6` = 32 Kbytes of flash, `T` = LQFP, `6` =
industrial temperature range, -40 to 85 °C. The **LQFP32** column of Table 13 (pp.34-40) is the one that
applies. Every pin number below comes from that column and was cross-checked against Figure 4 (LQFP32
pinout, p.31), rendered from the PDF, and against the filed symbol (part.json).

**Symbol cross-check.** All 32 symbol pin numbers match the datasheet pin for pin. One name differs:
the symbol calls pin 5 `VDDA`; Table 13 p.35 and Figure 4 p.31 call it `VDDA/VREF+`. Same pin, same
function — the symbol just drops the VREF+ half of the name. The symbol names pins 2/3 `PF0/OSC_IN` and
`PF1/OSC_OUT` exactly as Figure 4 does. Every symbol pin carries electrical_type `unspecified`, so the
symbol says nothing about direction; the types below come from the datasheet.

**What this package does not have** (Table 13 LQFP32 column reads "-"): VBAT, PC13/PC14/PC15 (so no
LSE crystal pins), VSSA/VREF-, a separate VREF+, PC0-PC12, PB2, PB8-PB15 and PD2. The datasheet does
not say what VBAT is tied to internally on packages without a VBAT pin.

## Supplies, and the VDD/VDDA rules

- **VDD** (pins 1, 17): 2.0 to 3.6 V operating (Table 19 p.51). Abs max VDD–VSS -0.3 to 4.0 V, a row
  that covers VDDA and VBAT as well (Table 16 p.49). The two VDD pins may differ by at most 50 mV
  (|ΔVDDx|, Table 16 p.49).
- **VDDA/VREF+** (pin 5): VDDA 2.0 to 3.6 V with OPAMP and DAC unused, **2.4 to 3.6 V if either is
  used** (Table 19 p.51; Table 3 p.14: ADC/COMP min 2 V, DAC/OPAMP min 2.4 V). It powers the ADCs, DACs,
  comparators, op amp, reset blocks, RCs and the PLL (§3.4.1 p.14).
- **VREF+ is bonded to VDDA on this package.** Table 13 p.35 gives LQFP32 pin 5 as one pin named
  "VDDA/VREF+", "Analog power supply/Positive reference voltage"; a separate VREF+ ball exists only on
  WLCSP49 (F7). So the ADC/DAC reference is whatever VDDA is, and cannot be set independently here. ADC
  input range VAIN is 0 to VDDA (Table 64 p.89); ADC accuracy in Table 68 p.95 is specified at
  "VDDA = VREF+".
- **VDDA ≥ VDD, and VDDA powers up first.** Table 16 note 1 p.49: "VDDA must power on before or at the
  same time as VDD in the power up sequence. VDDA must be greater than or equal to VDD." §3.4.1 p.14:
  "The VDDA voltage level must be always greater or equal to the VDD voltage level and must be provided
  first." Table 19 p.51 repeats it: VDDA "must have a potential equal to or higher than VDD". Table 16
  p.49 also has a row "VDD–VDDA, allowed voltage difference for VDD > VDDA, max 0.4 V" — a stress rating
  that sits beside, and does not relax, the operating rule; the datasheet does not reconcile the two.
  A board where VDD comes up ahead of VDDA, or sits above it, is a defect against the operating rule.
- **VSSA on LQFP32: the datasheet says nothing.** The VSSA/VREF- row of Table 13 (p.35) has "-" in the
  LQFP32 column (pin 8 on LQFP48, 12 on LQFP64, E7 on WLCSP49), and nowhere does the datasheet say where
  VSSA/VREF- goes on this package or whether it is joined to VSS inside. The only package-neutral
  statements are Table 16 note 1 p.49 and Table 17 note 1 p.50 ("All main power (VDD, VDDA) and ground
  (VSS, VSSA) pins must always be connected to the external power supply"), |VSSx − VSS| ≤ 50 mV
  "including VREF-" (Table 16 note 3 p.49), and VREF- = 0 V (Table 64 p.89). The analog return on this
  package is therefore through VSS pins 16/32 — by absence of any other pin, not by a datasheet
  statement.
- **Decoupling** (Figure 11 p.47): drawn for the generic 4 x VDD/VSS scheme — "4 x 100 nF + 1 x 4.7 µF"
  on VDD, "10 nF + 1 µF" on VDDA — and the Caution below it: each VDD/VSS and VDDA/VSSA pair decoupled
  with ceramic capacitors as close as possible to the pins. The figure is not package-specific; the
  datasheet gives no LQFP32-specific count.
- **Power-on/brown-out** (Table 21 p.52): POR/PDR rising 1.84/1.92/2.0 V, falling 1.8/1.88/1.96 V
  min/typ/max; POR temporization 1.5-4.5 ms. The PDR also watches VDDA if kept enabled in the option
  bytes; the POR watches only VDD. VDD and VDDA fall time rate ≥ 20 µs/V (Table 20 p.52).
- **Current into supply pins** (Table 17 p.50): 100 mA into each VDD line, 100 mA out of each VSS line;
  140 mA summed across all VDD lines and across all VSS lines.

## I/O structure codes, and what each one allows

Table 12 p.34 defines the codes; Table 16 p.49, Table 17 p.50 and Table 19 p.51 turn them into numbers.
The code for each pin is in its row below. **This package has only FT, FTf, TTa, RST and B pins** — the
TC pins (PC13-PC15) and the lone TT pin (PB10) are not bonded out on LQFP32.

- `FT` — "5 V tolerant I/O". Abs max VSS-0.3 to VDD+4.0 V (T16 p.49); operating -0.3 to 5.5 V
  (T19 p.51). **To sustain more than VDD+0.3 V the internal pull-up/pull-down must be disabled**
  (T19 n1 p.51, T50 n4 p.76). Injection -5 mA negative, **0 positive** — "positive injection is not
  possible on these I/Os" (T17 + n3 p.50).
- `FTf` — "5 V tolerant I/O, FM+ capable". Same voltage limits and injection as FT. In FM+ mode it sinks
  20 mA at VOL ≤ 0.4 V (T51 p.78).
- `TTa` — "3.3 V tolerant I/O directly connected to ADC". **Not 5 V tolerant.** Abs max VSS-0.3 to
  4.0 V (T16 p.49); operating -0.3 to VDDA+0.3 V (T19 p.51). Injection ±5 mA; positive injection is
  induced by VIN > VDDA, and negative injection disturbs analog performance (T17 + n5 p.50).
- `TT` — "3.3 V tolerant I/O"; `TC` — "Standard 3.3 V I/O". Not present on this package.
- `RST` — "Bi-directional reset pin with embedded weak pull-up resistor" (T12 p.34). NRST only.
- `B` — "Dedicated BOOT0 pin" (T12 p.34). BOOT0 only.

Table 12 p.34: unless a note says otherwise, all I/Os are floating inputs during and after reset.
Table 13 carries no such note on any LQFP32 pin.

## Per-pin rules a netlist review has to carry

- **The 5 V line on this package runs between pins 15 and 18.** Pins 6-15 (PA0-PA7, PB0, PB1) are all
  TTa: 4.0 V abs max, VDDA+0.3 V operating. A 5 V signal on any of them is a defect. The FT/FTf pins
  are 2, 3, 18-30.
- **Outputs** (T51 p.78): every I/O sinks or sources up to ±8 mA at VOL ≤ 0.4 V / VOH ≥ VDD-0.4 V
  (CMOS, 2.7 V < VDD < 3.6 V), and up to ±20 mA with relaxed levels, VOL ≤ 1.3 V / VOH ≥ VDD-1.3 V;
  below 2.7 V VDD, ±6 mA at 0.4 V. Output swing is referenced to VDD on every I/O, TTa included.
  **Abs max 25 mA sunk or sourced by any one I/O or control pin**, 80 mA summed in each direction
  (T17 p.50). The sum of I/O source current plus the MCU's own run current must stay within ΣIVDD
  140 mA, and likewise for sink and ΣIVSS (§6.3.14 p.78).
- **Inputs** (T50 p.75): TTa VIL ≤ 0.3 VDD+0.07, VIH ≥ 0.445 VDD+0.398 (design simulation); FT/FTf VIL
  ≤ 0.475 VDD-0.2, VIH ≥ 0.5 VDD+0.2 (design simulation); production-tested for all I/Os except BOOT0:
  VIL ≤ 0.3 VDD, VIH ≥ 0.7 VDD. Weak pull-up and pull-down 25/40/55 kΩ (T50 p.76).
- **Injection, as characterized** (T49 p.75, sample-based susceptibility, not a rating): PA0-PA7, PB0,
  PB1 -5/+5 mA (with induced leakage on others in that group outside -100/+900 µA); PF1 -0/+5 mA;
  BOOT0 -0 mA/NA; other FT and FTf -5 mA/NA; RESET -5/+5 mA. The note under it recommends a Schottky
  diode to ground on analog pins that may inject negative current. The rating is Table 17: ΣIINJ ≤
  ±25 mA summed across all pins.
- **NRST (pin 4)**: see its row. The datasheet does not state the output structure of the internal
  reset driver (Table 13 p.35 says "internal reset output (active low)"; Figure 24 p.81 draws only
  RPU, the Schmitt input and the filter), and gives no NRST output-low level or drive current.
- **BOOT0 (pin 31)**: see its row. §3.2.3 p.14 says BOOT0 and the BOOT1 option bit select among boot from
  user flash, system memory (the bootloader, on USART1 PA9/PA10, USART2 PA2/PA3, I2C1 PB6/PB7) and SRAM.
  **The datasheet does not give the BOOT0 level-to-boot-mode table**; it is not in this document.
- **Debug pins.** PA13 (JTMS/SWDAT), PA14 (JTCK/SWCLK), PA15 (JTDI), PB3 (JTDO/TRACESWO), PB4 (NJTRST)
  are listed as alternate functions in Table 13; the pin name "function after reset" column gives them
  as PA13/PA14/PA15/PB3/PB4, with no note. The datasheet says nothing about debug pull-ups or pull-downs
  on these pins at reset.
- **OSC_IN as an external clock input** (T36 p.66): VHSEH 0.7 VDD to VDD, VHSEL VSS to 0.3 VDD. PF0 is
  FT, but a bypass clock is specified only up to VDD. HSE crystal 4 to 32 MHz (T38 p.67).
- **ESD** (T47 p.74): 2000 V HBM (class 2), 250 V CDM (class II). Latch-up class II level A (T48 p.74).
- **Thermal** (T18 p.50, T19 p.51, T80 p.117): TSTG -65 to +150 °C, TJ max 150 °C. Suffix 6: TA -40 to
  85 °C at max power dissipation (to 105 °C in low-dissipation state), TJ -40 to 105 °C. PD 333 mW for
  LQFP32 at TA 85 °C. θJA 60 °C/W.

## Source keys

- `T13 p.NN` = Table 13, STM32F334x4/6/8 pin definitions, §4 Pinout and pin descriptions, pp.34-40 — the
  LQFP32 pin number, pin type and I/O structure columns. The page given on each row is the page that
  pin's row is printed on (VDD pin 1 is printed last, p.40).
- `T13 n2`/`n3 p.40` = notes 2 ("Fast ADC channel") and 3 (reduced touch-sensing sensitivity) under
  Table 13, p.40.
- `T12 p.34` = Table 12, Legend/abbreviations used in the pinout table, §4 p.34.
- `Fig.4 p.31` = Figure 4, LQFP32 pinout, §4 p.31.
- `§3.4.1 p.14` = Power supply schemes, §3.4.1 p.14, with Table 3, VDDA ranges for analog peripherals.
- `Fig.11 p.47` = Figure 11, Power-supply scheme, §6.1.6 p.47.
- `T16 p.49` = Table 16, Voltage characteristics, §6.2 Absolute maximum ratings, p.49 (and notes 1-3).
- `T17 p.50` = Table 17, Current characteristics, §6.2 p.50 (and notes 1-6).
- `T18 p.50` = Table 18, Thermal characteristics, §6.2 p.50.
- `T19 p.51` = Table 19, General operating conditions, §6.3.1 p.51.
- `T20/T21 p.52` = Tables 20-21, power-up/down conditions and embedded reset block, §6.3.2-6.3.3 p.52.
- `T49 p.75` = Table 49, I/O current injection susceptibility, §6.3.13 p.75.
- `T50 pp.75-76` = Table 50, I/O static characteristics, §6.3.14 pp.75-76.
- `T51 p.78` = Table 51, Output voltage characteristics, §6.3.14 p.78.
- `T53 p.80` = Table 53, NRST pin characteristics, §6.3.15 p.80; `Fig.24 p.81` = Figure 24, Recommended
  NRST pin protection, p.81.
- `T64 p.89` = Table 64, ADC characteristics, §6.3.19 pp.88-90.
- `T69 p.96` = Table 69, DAC characteristics, §6.3.20 pp.96-97.
- `T36 p.66` = Table 36, High-speed external user clock characteristics, §6.3.7 p.66; `T38 p.67` = Table 38,
  HSE oscillator characteristics, p.67.
- `T47/T48 p.74` = Tables 47-48, ESD absolute maximum ratings and electrical sensitivities, §6.3.12 p.74.
- `T80 p.117` = Table 80, Package thermal characteristics, §7.6 p.117.
- `T81 p.119` = Table 81, Ordering information scheme, §8 p.119.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VDD | power_in | in | 2.0 to 3.6 V operating; -0.3 to 4.0 V abs max | Digital supply. Must not exceed VDDA and must not come up before it. 100 mA max per VDD line, 140 mA summed; within 50 mV of pin 17 | T13 p.40; Fig.4 p.31; T16 p.49; T17 p.50; T19 p.51 |
| 2 | PF0/OSC_IN | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant (5.5 V operating, pull-up/down off above VDD+0.3 V). Injection -5 mA, 0 positive. Additional function OSC_IN (HSE crystal in, 4-32 MHz); as a bypass clock input VHSEH is specified only up to VDD | T13 p.34; T16 p.49; T17 p.50; T19 p.51; T36 p.66 |
| 3 | PF1/OSC_OUT | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant (5.5 V operating, pull-up/down off above VDD+0.3 V). Injection rating -5 mA, 0 positive; T49 characterizes PF1 at -0/+5 mA. Additional function OSC_OUT (HSE crystal out) | T13 p.34; T16 p.49; T17 p.50; T19 p.51; T49 p.75 |
| 4 | NRST | logic_io | io | pulled to VDD; -0.3 to 4.0 V abs max | RST structure — **not 5 V tolerant**: RST is not named in T16, so it falls under "any other pin", 4.0 V. T19 gives no operating VIN row for RST. Permanent pull-up RPU 25/40/55 kΩ to VDD. VIL ≤ 0.3 VDD+0.07, VIH ≥ 0.445 VDD+0.398, 200 mV hysteresis; pulses ≤ 100 ns filtered, ≥ 500 ns not filtered. Injection ±5 mA. Fig.24 recommends 0.1 µF to ground close to the pin; the level must be able to go below VIL max or reset is not taken. Output structure of the internal reset driver is not stated | T13 p.35; T12 p.34; T16 p.49; T17 p.50; T53 p.80; Fig.24 p.81 |
| 5 | VDDA/VREF+ | power_in | in | 2.0 to 3.6 V operating, 2.4 V min with DAC or OPAMP in use; -0.3 to 4.0 V abs max | Analog supply **and** ADC/DAC positive reference, bonded together on this package (separate VREF+ only on WLCSP49). **Must be ≥ VDD and must power on before or with VDD.** VSSA has no pin on LQFP32 and the datasheet does not say where it is returned. Decouple 10 nF + 1 µF per Fig.11 | T13 p.35; Fig.4 p.31; §3.4.1 p.14; T16 n1 p.49; T19 p.51; Fig.11 p.47 |
| 6 | PA0 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TTa — 3.3 V tolerant, not 5 V tolerant.** Operating -0.3 to VDDA+0.3 V; injection ±5 mA (positive above VDDA). Additional functions ADC1_IN1 (fast channel), RTC_TAMP2/WKUP1 | T13 p.35 + n2 p.40; T16 p.49; T17 p.50; T19 p.51 |
| 7 | PA1 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TTa — not 5 V tolerant.** Operating -0.3 to VDDA+0.3 V; injection ±5 mA. Additional functions ADC1_IN2 (fast), RTC_REFIN | T13 p.35 + n2 p.40; T16 p.49; T17 p.50; T19 p.51 |
| 8 | PA2 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TTa — not 5 V tolerant.** Operating -0.3 to VDDA+0.3 V; injection ±5 mA. Additional functions ADC1_IN3 (fast), COMP2_INM. USART2_TX bootloader pin | T13 p.35 + n2 p.40; T16 p.49; T17 p.50; T19 p.51; §3.2.3 p.14 |
| 9 | PA3 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TTa — not 5 V tolerant.** Operating -0.3 to VDDA+0.3 V; injection ±5 mA. Additional function ADC1_IN4 (fast). USART2_RX bootloader pin | T13 p.35 + n2 p.40; T16 p.49; T17 p.50; T19 p.51; §3.2.3 p.14 |
| 10 | PA4 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TTa — not 5 V tolerant.** Operating -0.3 to VDDA+0.3 V; injection ±5 mA. Additional functions ADC2_IN1 (fast), DAC1_OUT1 (buffer on: 0.2 V to VDDA-0.2 V, T69 p.96), COMP2/4/6_INM4. Reduced touch-sensing sensitivity | T13 p.35 + n2,n3 p.40; T16 p.49; T17 p.50; T19 p.51; T69 p.96 |
| 11 | PA5 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TTa — not 5 V tolerant.** Operating -0.3 to VDDA+0.3 V; injection ±5 mA. Additional functions ADC2_IN2 (fast), DAC1_OUT2, OPAMP2_VINM. Reduced touch-sensing sensitivity | T13 p.36 + n2,n3 p.40; T16 p.49; T17 p.50; T19 p.51 |
| 12 | PA6 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TTa — not 5 V tolerant.** Operating -0.3 to VDDA+0.3 V; injection ±5 mA. Additional functions ADC2_IN3 (fast), DAC2_OUT1, OPAMP2_VOUT. Reduced touch-sensing sensitivity | T13 p.36 + n2,n3 p.40; T16 p.49; T17 p.50; T19 p.51 |
| 13 | PA7 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TTa — not 5 V tolerant.** Operating -0.3 to VDDA+0.3 V; injection ±5 mA. Additional functions ADC2_IN4 (fast), COMP2_INP, OPAMP2_VINP | T13 p.36 + n2 p.40; T16 p.49; T17 p.50; T19 p.51 |
| 14 | PB0 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TTa — not 5 V tolerant.** Operating -0.3 to VDDA+0.3 V; injection ±5 mA. Additional functions ADC1_IN11, COMP4_INP, OPAMP2_VINP | T13 p.36; T16 p.49; T17 p.50; T19 p.51 |
| 15 | PB1 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TTa — not 5 V tolerant.** Operating -0.3 to VDDA+0.3 V; injection ±5 mA. Additional function ADC1_IN12 | T13 p.36; T16 p.49; T17 p.50; T19 p.51 |
| 16 | VSS | ground | - | 0 V reference | Digital ground. 100 mA max out per VSS line, 140 mA summed; within 50 mV of every other ground | T13 p.36; T16 p.49; T17 p.50 |
| 17 | VDD | power_in | in | 2.0 to 3.6 V operating; -0.3 to 4.0 V abs max | Digital supply, second pin. Same rules as pin 1; within 50 mV of it | T13 p.37; T16 p.49; T17 p.50; T19 p.51 |
| 18 | PA8 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant (5.5 V operating, pull-up/down off above VDD+0.3 V). Injection -5 mA, 0 positive. Alternate functions include MCO, HRTIM1_CHA1 | T13 p.37; T16 p.49; T17 p.50; T19 p.51 |
| 19 | PA9 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant (5.5 V operating, pull-up/down off above VDD+0.3 V). Injection -5 mA, 0 positive. USART1_TX bootloader pin; HRTIM1_CHA2 | T13 p.37; T16 p.49; T17 p.50; T19 p.51; §3.2.3 p.14 |
| 20 | PA10 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant (5.5 V operating, pull-up/down off above VDD+0.3 V). Injection -5 mA, 0 positive. USART1_RX bootloader pin; HRTIM1_CHB1 | T13 p.38; T16 p.49; T17 p.50; T19 p.51; §3.2.3 p.14 |
| 21 | PA11 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant (5.5 V operating, pull-up/down off above VDD+0.3 V). Injection -5 mA, 0 positive. CAN_RX, HRTIM1_CHB2 | T13 p.38; T16 p.49; T17 p.50; T19 p.51 |
| 22 | PA12 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant (5.5 V operating, pull-up/down off above VDD+0.3 V). Injection -5 mA, 0 positive. CAN_TX, HRTIM1_FLT1 | T13 p.38; T16 p.49; T17 p.50; T19 p.51 |
| 23 | PA13 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant (5.5 V operating, pull-up/down off above VDD+0.3 V). Injection -5 mA, 0 positive. JTMS/SWDAT alternate function; datasheet silent on any debug pull at reset | T13 p.38; T16 p.49; T17 p.50; T19 p.51 |
| 24 | PA14 | logic_io | io | 0 to VDD out, 20 mA sink in FM+; -0.3 to VDD+4.0 V abs max | FTf, 5 V tolerant, FM+ capable (I2C1_SDA). Injection -5 mA, 0 positive. JTCK/SWCLK alternate function; datasheet silent on any debug pull at reset | T13 p.38; T16 p.49; T17 p.50; T19 p.51; T51 p.78 |
| 25 | PA15 | logic_io | io | 0 to VDD out, 20 mA sink in FM+; -0.3 to VDD+4.0 V abs max | FTf, 5 V tolerant, FM+ capable (I2C1_SCL). Injection -5 mA, 0 positive. JTDI alternate function | T13 p.38; T16 p.49; T17 p.50; T19 p.51; T51 p.78 |
| 26 | PB3 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant (5.5 V operating, pull-up/down off above VDD+0.3 V). Injection -5 mA, 0 positive. JTDO/TRACESWO alternate function | T13 p.39; T16 p.49; T17 p.50; T19 p.51 |
| 27 | PB4 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant (5.5 V operating, pull-up/down off above VDD+0.3 V). Injection -5 mA, 0 positive. NJTRST alternate function | T13 p.39; T16 p.49; T17 p.50; T19 p.51 |
| 28 | PB5 | logic_io | io | 0 to VDD out; -0.3 to VDD+4.0 V abs max | FT, 5 V tolerant (5.5 V operating, pull-up/down off above VDD+0.3 V). Injection -5 mA, 0 positive. I2C1_SMBA, SPI1_MOSI | T13 p.39; T16 p.49; T17 p.50; T19 p.51 |
| 29 | PB6 | logic_io | io | 0 to VDD out, 20 mA sink in FM+; -0.3 to VDD+4.0 V abs max | FTf, 5 V tolerant, FM+ capable (I2C1_SCL). Injection -5 mA, 0 positive. I2C1 bootloader pin | T13 p.39; T16 p.49; T17 p.50; T19 p.51; T51 p.78; §3.2.3 p.14 |
| 30 | PB7 | logic_io | io | 0 to VDD out, 20 mA sink in FM+; -0.3 to VDD+4.0 V abs max | FTf, 5 V tolerant, FM+ capable (I2C1_SDA). Injection -5 mA, 0 positive. I2C1 bootloader pin | T13 p.39; T16 p.49; T17 p.50; T19 p.51; T51 p.78; §3.2.3 p.14 |
| 31 | BOOT0 | logic_in | in | 0 to 9 V abs max | Dedicated BOOT0 pin, structure B, input only. Operating 0 to 5.5 V. VIL ≤ 0.3 VDD-0.3, VIH ≥ 0.2 VDD+0.95 (design simulation), 300 mV hysteresis. No negative input allowed (abs max min 0 V); injection rating -5 mA/0 positive in T17, characterized -0 mA/NA in T49. The datasheet does not give which BOOT0 level selects which boot mode | T13 p.39; T12 p.34; T16 p.49; T17 p.50; T19 p.51; T49 p.75; T50 pp.75-76; §3.2.3 p.14 |
| 32 | VSS | ground | - | 0 V reference | Digital ground. 100 mA max out per VSS line, 140 mA summed; within 50 mV of every other ground | T13 p.40; T16 p.49; T17 p.50 |
