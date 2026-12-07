# STM32H503KBU6 — Arm Cortex-M33 250 MHz MCU with FPU, 128 Kbyte flash, 32 Kbyte RAM, USB FS, UFQFPN32

- datasheet: datasheet.pdf — ST DS14053 Rev 4, October 2024, "STM32H503xx" (every page footer reads
  "DS14053 Rev 4"). One datasheet for the WLCSP25, UFQFPN32, LQFP48, UFQFPN48 and LQFP64 packages; Table 10
  (pp.52-63) carries a separate UFQFPN32 pin-number column, and every pin number below was read out of that
  column and cross-checked against Figure 5 (UFQFPN32 pinout, p.48). Companions read for the boot rules:
  RM0492 Rev 3 (reference manual, §4 Boot modes, Table 8 p.91) and AN2606 Rev 71 (system memory boot mode,
  Table 2 p.37 and §57 STM32H503xx pp.306-309).
- package: VQFN-32 5 x 5 mm, 0.5 mm pitch (ST calls it UFQFPN32), exposed pad 3.5 x 3.5 mm typ (Table 93 p.159; D2/E2 3.4-3.6 mm).
  Filed footprint: VQFN-32_L5.0-W5.0-P0.5-TL-EP3.5. LCSC C22385521.
- supply pin: 1, 17 (VDD); 5 (VDDA/VREF+); 16 (VCAP, the core regulator's output); ground 33 (exposed pad,
  VSS/VSSA/VREF-)
- extracted: 2026-12-06

## Which part and column this is

Order code, §7 p.169: `K` = 32 pins, `B` = 128 Kbytes flash, `U` = UFQFPN, `6` = -40 to 85 °C. The
**UFQFPN32** column of Table 10 is the one that applies. Table 2 p.13 gives the KB 26 GPIOs, 3 wake-up pins,
no I/O down to 1.08 V (VDDIO2 is a pin on WLCSP25 only).

**Symbol cross-check.** The filed symbol (JLC/EasyEDA) has 33 pins: 1-32 by package number, all names as in
Figure 5 p.48 (pin 2 `PC14-OSC32_IN`, 3 `PC15-OSC32_OUT`, 5 `VDDA/VREF+`, 16 `VCAP`), and 33 `EP`. All 33
match the datasheet number for number. Every symbol pin is `unspecified`; the types below are the
datasheet's. The symbol is a plain box in package order: 1-16 down the left, 17-32 up the right, EP on top.

**What this package does not have** (Table 10, UFQFPN32 column "-"): VBAT (no backup supply pin: the
backup domain runs from VDD), PC13, PH0/PH1 (so **no HSE crystal pins**; the LSE crystal pins PC14/PC15 are
here), PA10, PB2, PB10, PB12-PB14, PC0-PC12, PD2, a separate VSS pin, VSSA, a separate VREF+ and VDDIO2.

## Supplies

- **VDD** (pins 1, 17): 1.71 to 3.6 V operating (Table 16 p.74), abs max -0.3 to 4.0 V (Table 13 p.72).
  **USB needs 3.0 to 3.6 V** (Table 85 p.150; functional to 2.7 V, degraded). |ΔVDDx| ≤ 50 mV between the
  two VDD pins (Table 13 p.73). 100 mA max into each VDD pin, 200 mA summed (Table 14 p.73). POR/PDR rising
  1.62/1.67/1.71 V, falling 1.58/1.62/1.68 V; BOR3 rising 2.63/2.70/2.78 V (Table 20 p.80).
- **VDDA/VREF+** (pin 5): one pin; VREF+ is bonded to VDDA and VREF- to VSSA on this package (§3.8.1 p.20).
  1.62 V min with ADC or COMP, 1.8 V with DAC, 2.0 V with OPAMP, to 3.6 V; 0 V allowed when none is used
  (Table 16 p.74). "Must preferably be connected to VDD when these peripherals are not used" (§3.8.1 p.20).
  **Sequencing:** while VDD < 1 V, VDDA must stay below VDD + 300 mV; above 1 V the supplies are independent
  (§3.8.1 p.21). VDDA on the VDD net meets it with nothing to do.
- **VCAP** (pin 16): the LDO's VCORE output, 0.95 to 1.40 V by voltage scale (Table 16 p.75). **One VCAP pin
  on this package, so one 4.7 µF** (Caution under Figure 11 p.71); Table 18 p.78: ESR < 100 mΩ, ±20 % on the
  value. Not a supply input and not to be loaded; regulator off (bypass) is the other case Figure 11 draws.
- **VSS/VSSA/VREF-** (pin 33, the exposed pad): the only ground on UFQFPN32 (Figure 5 p.48). "This backside
  pad must be connected and soldered to PCB ground" (Figure 38 note 3, p.158).
- **Decoupling** (Figure 11 p.71): 100 nF at each VDD pin plus one 4.7 µF on VDD; 100 nF plus 1 µF at
  VDDA/VREF+; VCAP 4.7 µF on a one-VCAP package (Caution p.71). The Caution on p.72: each supply pair
  decoupled with ceramic caps as close as possible to the pins, "not recommended to remove filtering
  capacitors".

## Boot: BOOT0 (pin 31), and why it needs a pull-down

- RM0492 Table 8 p.91, PRODUCT_STATE Open (as shipped): **BOOT0 = 0 boots user flash at NSBOOTADD
  (0x0800 0000 from ST); BOOT0 = 1 runs the bootloader.** Provisioning: always the bootloader. Provisioned /
  closed / locked: BOOT0 ignored. There is no option bit that ignores the pin in the Open state (no
  nSWBOOT0 on this chip), and no "empty flash goes to the bootloader" rule: AN2606 Table 2 p.37, Pattern 17,
  is only "PRODUCT_STATE = Open and Boot0(pin) = 1" or "PRODUCT_STATE = Provisioning". **A blank chip with
  BOOT0 low runs erased flash: the first program goes in by SWD or with BOOT0 held high.**
- BOOT0 input: VIL ≤ 0.19 VDD + 0.1, VIH ≥ 0.17 VDD + 0.6 (design), 200 mV hysteresis; leakage max "15"
  with the unit cell of its row left blank (Table 53 p.109; the other leakage rows are in nA, the same row
  on ST's H7 datasheets is µA: read it as 15 µA, the safe way). No internal pull is listed for BOOT0. Abs max
  VSS-0.3 to min(VDD+4.0, 6.0) V (Table 13 p.73). Pin type I, structure B, "Dedicated BOOT pin" (Table 9
  p.51, Table 10 p.63).
- ROM bootloader on this package (AN2606 Table 128 pp.306-309): **USB DFU on PA11/PA12** (HSI48 with CRS
  from SOF, no crystal; "No external pull-up resistor is required"); USART1 TX PA9 (its RX PA10 is not
  bonded on UFQFPN32); USART2 PA5 TX / PA15 RX; USART3 PA4 TX / PA3 RX; I2C2 PB3 SCL / PB4 SDA; I3C1 PB6/PB7;
  FDCAN1 PB5 RX / PB15 TX; SPI1 PA7 MOSI / PA0 MISO / PA8 SCK / PB8 NSS.

## I/O structure codes

Table 9 p.51. All I/Os are analog inputs during and after reset unless a note says otherwise (Table 9).

- `FT_xxx` — 5 V tolerant. Abs max VSS-0.3 to min(min(VDD, VDDA)+4.0, 6.0) V (Table 13 p.73); operating
  -0.3 to min(min(VDD, VDDA)+3.6, 5.5) V, **pull-up/down disabled above VDD+0.3 V** (Table 16 p.75 n4, n5).
- `TT_xx` — 3.6 V tolerant, **not 5 V tolerant**: abs max 4.0 V (Table 13 p.73), operating -0.3 to
  VDD+0.3 V (Table 16 p.75). On this package: PA4, PA5, PA7.
- Options: `_a` analog switch on VDDA, `_f` Fm+ (20 mA sink at 0.4 V), `_h` high-speed low-voltage mode,
  `_s` supplied by VDDIO2 (= VDD on this package), `_t` tamper.
- `RST` — bidirectional reset with embedded weak pull-up. `B` — dedicated BOOT pin.
- **Inputs** (Table 53 p.109): tested VIL ≤ 0.3 VDD, VIH ≥ 0.7 VDD; by design VIL ≤ 0.4 VDD - 0.1,
  VIH ≥ 0.52 VDD + 0.18; hysteresis 250 mV. Leakage ±200 nA (FT, TT at or below VDD); 2500 nA FT up to
  VDD+1 V. Pull-up and pull-down 30/40/50 kΩ.
- **Outputs** (Table 54 p.111): ±8 mA at VOL ≤ 0.4 V / VOH ≥ VDD-0.4 V (2.7 to 3.6 V); ±20 mA at 1.3 V;
  ±4 mA at 0.4 V from 1.71 V. Abs max **20 mA per pin**, 140 mA summed each way (Table 14 p.73). PC14/PC15
  only 0.5 mA at 0.4 V (Table 56 p.112), and from the backup switch: 2 MHz, 30 pF, never a current source
  (Table 10 note 1, p.63).
- **Injection** (Table 14 p.73): -5 mA / 0 on FT, TT and NRST; ±25 mA summed. Characterized (Table 52 p.108):
  PA4, PA5, PB1 take 0 either way; the others -5 mA.
- **Debug pins at reset** (Table 10 note 3, p.63): PA13, PA14, PA15, PB3, PB4 come up as JTAG/SWD with
  pull-up on PA15, PA13, PB4 and pull-down on PA14.
- **ESD** (Table 50 p.107): 2000 V HBM (class 2), 500 V CDM (C2a). Latch-up class II level A (Table 51 p.107).
- **Thermal**: TJ max 130 °C, 105 °C in VOS0 (Table 15 p.74); TA -40 to 85 °C for suffix 6; PD 1122 mW at
  85 °C on UFQFPN32 (Table 16 p.76); θJA 40.1, θJB 22.1, θJC 19.4 °C/W (Table 97 p.168).

## Source keys

`T10 p.NN` = Table 10, pin/ball definition, the page that pin's row is printed on (pp.52-63). `Fig.5 p.48` =
UFQFPN32 pinout. Alternate functions as listed in Table 10 and Tables 11-12 (pp.64-69). `T13`/`T14`/`T15` =
voltage, current and thermal ratings pp.72-74; `T16` = general operating conditions pp.74-76; `Fig.11 p.71` =
power supply scheme; `T18 p.78` = VCAP; `T53 p.109` = I/O static; `T54 p.111` = outputs; `T61 p.121` = NRST;
`Fig.19 p.122` = recommended NRST protection; `T85 p.150` = USB DC.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VDD | power_in | in | 1.71 to 3.6 V operating (3.0 V min for USB); -0.3 to 4.0 V abs max | I/O, regulator and system supply. 100 nF here plus the one 4.7 µF bulk (Fig.11). 100 mA max per pin, 200 mA summed; within 50 mV of pin 17 | T10 p.63; Fig.5 p.48; T13 p.72; T14 p.73; T16 p.74; T85 p.150; Fig.11 p.71 |
| 2 | PC14-OSC32_IN | logic_io | io | 0 to VDD out, 0.5 mA at 0.4 V; FT abs max | FT. LSE crystal in (32.768 kHz). Supplied through the backup switch: 2 MHz, 30 pF max, never a current source | T10 p.52 + n1,n2 p.63; T56 p.112 |
| 3 | PC15-OSC32_OUT | logic_io | io | 0 to VDD out, 0.5 mA at 0.4 V; FT abs max | FT. LSE crystal out. Same backup-switch limits as PC14 | T10 p.52 + n1,n2 p.63; T56 p.112 |
| 4 | NRST | logic_io | io | pulled to VDD; -0.3 to 4.0 V abs max ("any other pin") | RST: permanent pull-up RPU 30/40/50 kΩ. Pulses ≤ 50 ns filtered, ≥ 350 ns not filtered. Fig.19 recommends 0.1 µF to ground at the pin. Injection -5/0 mA | T10 p.52; T13 p.73; T14 p.73; T61 p.121; Fig.19 p.122 |
| 5 | VDDA/VREF+ | power_in | in | 0 or 1.62 (ADC/COMP), 1.8 (DAC), 2.0 (OPAMP) to 3.6 V; -0.3 to 4.0 V abs max | Analog supply and ADC/DAC reference, one pin. Tie to VDD when analog is unused (§3.8.1). 100 nF + 1 µF (Fig.11). Below VDD = 1 V it must stay under VDD + 0.3 V | T10 p.53; §3.8.1 pp.20-21; T13 p.72; T16 p.74; Fig.11 p.71 |
| 6 | PA0 | logic_io | io | 0 to VDD out; FT abs max | FT_ah. SPI1_MISO/I2S1_SDI, USART1/2/3_CTS, I2S2_MCK; ADC1_INP0, OPAMP1_VINP, COMP1_INP1, TAMP_IN2, WKUP1. ROM SPI1 MISO | T10 p.53; AN2606 T128 p.307 |
| 7 | PA1 | logic_io | io | 0 to VDD out; FT abs max | FT_ah. **SPI1_NSS/I2S1_WS**, USART1_RX, USART2_RTS, SPI3_SCK; ADC1_INP1 | T10 p.53 |
| 8 | PA2 | logic_io | io | 0 to VDD out; FT abs max | FT_ah. **USART2_TX**, USART1_TX, LPUART1_RX, SPI1_SCK/I2S1_CK; ADC1_INP14, WKUP2 | T10 p.54; T11 p.64 |
| 9 | PA3 | logic_io | io | 0 to VDD out; FT abs max | FT_ah. **USART2_RX**, USART3_RX, LPUART1_TX, SPI1_MISO/I2S1_SDI; ADC1_INP15. ROM USART3 RX | T10 p.54; T11 p.64; AN2606 T128 p.306 |
| 10 | PA4 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TT_ah: not 5 V tolerant**, injection 0 characterized. **SPI1_MOSI/I2S1_SDO**, SPI1_NSS/I2S1_WS, USART3_TX; DAC1_OUT1, ADC1_INP18. ROM USART3 TX | T10 p.54; T13 p.73; T52 p.108; AN2606 T128 p.306 |
| 11 | PA5 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TT_ah: not 5 V tolerant**, injection 0 characterized. **SPI1_SCK/I2S1_CK**, I2S1_MCK, USART2_TX, USART3_RX; DAC1_OUT2, ADC1_INP19. ROM USART2 TX | T10 p.55; T13 p.73; T52 p.108; AN2606 T128 p.306 |
| 12 | PA6 | logic_io | io | 0 to VDD out; FT abs max | FT_ah. **SPI1_MISO/I2S1_SDI**, TIM1_BKIN, TIM3_CH1; ADC1_INP3 | T10 p.55 |
| 13 | PA7 | logic_io | io | 0 to VDD out; -0.3 to 4.0 V abs max | **TT_ah: not 5 V tolerant.** **I2S1_MCK** (AF4), SPI1_MOSI/I2S1_SDO, AUDIOCLK, USART1/3_RTS; OPAMP1_VOUT, ADC1_INP7. ROM SPI1 MOSI | T10 p.55; T11 p.64; T13 p.73 |
| 14 | PB0 | logic_io | io | 0 to VDD out; FT abs max | FT_ah. USART2_TX, TIM1/TIM3 channels; ADC1_INP9, OPAMP1_VINP, COMP1_INP2 | T10 p.56 |
| 15 | PB1 | logic_io | io | 0 to VDD out; FT abs max | FT_ah, injection 0 characterized. USART2_RX, SPI2_MOSI/I2S2_SDO, COMP1_OUT; ADC1_INP5 | T10 p.56; T52 p.108 |
| 16 | VCAP | power_out | out | 0.95 to 1.40 V (VCORE by voltage scale) | Core LDO output: **4.7 µF to ground, ESR < 100 mΩ** on a one-VCAP package. Load nothing else on it | T10 p.56; T16 p.75; Fig.11 + Caution p.71; T18 p.78 |
| 17 | VDD | power_in | in | as pin 1 | Second VDD: 100 nF here. Within 50 mV of pin 1 | T10 p.56; T13 p.73; Fig.11 p.71 |
| 18 | PB15 | logic_io | io | 0 to VDD out; FT abs max | FT_ah. USART1_RX, USART2_RX, LPUART1_RX, SPI2_MOSI/I2S2_SDO, I2S3_MCK, FDCAN1_TX; PVD_IN. ROM FDCAN1 TX | T10 p.57; AN2606 T128 p.308 |
| 19 | PA8 | logic_io | io | 0 to VDD out; FT abs max | FT_hs. MCO1, SPI1_SCK/I2S1_CK, USART2_TX, USART1_CK, USB_SOF, FDCAN1_RX. ROM SPI1 SCK | T10 p.58 |
| 20 | PA9 | logic_io | io | 0 to VDD out; FT abs max | FT_hs. USART1_TX, LPUART1_TX, SPI1_MISO/I2S1_SDI, SPI2_SCK. ROM USART1 TX (its RX, PA10, is not on this package) | T10 p.59; AN2606 T128 p.306 |
| 21 | PA11 | logic_io | io | 0 to VDD out; FT abs max | FT_h. **USB_DM**, FDCAN1_RX, USART1_RX, USART2_RX. ROM DFU. RPD 14.25-24.8 kΩ when the transceiver pulls down | T10 p.59; T85 p.150; AN2606 T128 p.308 |
| 22 | PA12 | logic_io | io | 0 to VDD out; FT abs max | FT_h. **USB_DP**, FDCAN1_TX, USART1_TX. ROM DFU. The 1.5 kΩ-class pull-up is on the die (RPU 0.9-1.575 kΩ idle) | T10 p.59; T85 p.150; AN2606 T128 p.308 |
| 23 | PA13 | logic_io | io | 0 to VDD out; FT abs max | FT_h. **JTMS/SWDIO** after reset, internal pull-up on | T10 p.60 + n3 p.63 |
| 24 | PA14 | logic_io | io | 0 to VDD out; FT abs max | FT_h. **JTCK/SWCLK** after reset, internal pull-down on | T10 p.60 + n3 p.63 |
| 25 | PA15 | logic_io | io | 0 to VDD out; FT abs max | FT_hs. JTDI after reset (pull-up on). SPI1_NSS/I2S1_WS, USART2_RX. ROM USART2 RX | T10 p.60 + n3 p.63; AN2606 T128 p.306 |
| 26 | PB3 | logic_io | io | 0 to VDD out; FT abs max | FT_fhs. **JTDO/TRACESWO** after reset. SPI1_SCK/I2S1_CK, I2C2_SCL, CRS_SYNC. ROM I2C2 SCL | T10 p.61 + n3 p.63; AN2606 T128 p.307 |
| 27 | PB4 | logic_io | io | 0 to VDD out; FT abs max | FT_fhs. NJTRST after reset (pull-up on). SPI1_MISO/I2S1_SDI, I2C2_SDA. ROM I2C2 SDA | T10 p.62 + n3 p.63; AN2606 T128 p.307 |
| 28 | PB5 | logic_io | io | 0 to VDD out; FT abs max | FT_fhs. I2C1_SDA, SPI1_MOSI/I2S1_SDO, FDCAN1_RX, USART2_RX. ROM FDCAN1 RX | T10 p.62 |
| 29 | PB6 | logic_io | io | 0 to VDD out, 20 mA Fm+ sink; FT abs max | FT_fhs. **I2C1_SCL**, I2S1_MCK, USART1_TX, I3C1_SCL. ROM I3C1 SCL | T10 p.62; T54 p.111 |
| 30 | PB7 | logic_io | io | 0 to VDD out, 20 mA Fm+ sink; FT abs max | FT_fhs. **I2C1_SDA**, USART1_RX, I3C1_SDA, AUDIOCLK; WKUP5. ROM I3C1 SDA | T10 p.63; T54 p.111 |
| 31 | BOOT0 | logic_in | in | -0.3 to min(VDD+4.0, 6.0) V abs max | Dedicated BOOT pin, input only, no internal pull listed. VIL ≤ 0.19 VDD + 0.1, VIH ≥ 0.17 VDD + 0.6, 200 mV hysteresis, leakage 15 (µA read; unit cell blank). High through reset in the Open state runs the ROM bootloader; nothing ignores the pin | T10 p.63; T9 p.51; T13 p.73; T53 p.109; RM0492 T8 p.91; AN2606 T2 p.37 |
| 32 | PB8 | logic_io | io | 0 to VDD out; FT abs max | FT_fhs. I2C1_SCL, SPI1_NSS/I2S1_WS, I2C2_SDA, FDCAN1_RX. ROM SPI1 NSS | T10 p.63 |
| 33 | EP (VSS/VSSA/VREF-) | ground | - | 0 V reference | The exposed pad is the package's only ground, digital and analog; solder it to ground. 100 mA max per VSS line, 200 mA summed | Fig.5 p.48; Fig.38 n3 p.158; T14 p.73 |
