# STM32G474RBT3 — Arm Cortex-M4F 170 MHz MCU, 128 Kbyte flash, 128 Kbyte RAM, LQFP64

- datasheet: datasheet.pdf — ST DS12288 Rev 5, October 2020 (via LCSC's mirror of C1235414).
  Covers STM32G474xB/xC/xE in every package; LQFP64 numbers read from the "LQFP64" column of
  Table 12 (pin definition), and they match the filed symbol.
- package: LQFP64, 10 x 10 mm, 0.5 mm pitch
- extracted: 2026-09-30 boot and bootloader facts; 2026-10-06 the pin table below (skiff), from
  DS Table 12 (pin definitions, LQFP64 column), Table 14 p.82 (voltage), Table 15 p.83 (current),
  Table 21 (general operating conditions).

## Boot and the ROM bootloader

Sources beyond the datasheet: AN2606 Rev 61 (January 2024, §47 "STM32G47xxx/48xxx devices
bootloader" p.233-237, and Table 2 p.30-31); ST's CMSIS header `stm32g474xx.h`
(STMicroelectronics/cmsis-device-g4) for FLASH_OPTR bit positions; RM0440's ST production
value for FLASH_OPTR, 0xFFEF F8AA, as quoted by ST on community.st.com (thread "Factory default
value of FLASH_OPTR"). ST's own site refused downloads on 9/30, so AN2606 came from a mirror; the
current revision is Rev 70.

- **A new chip boots from the PB8-BOOT0 pin (pin 61).** Entry is AN2606 Pattern 14: BOOT_LOCK = 0,
  nBOOT1 = 1, nSWBOOT0 = 1 and BOOT0 pin high (Table 2 p.31). The production FLASH_OPTR 0xFFEF F8AA
  decodes to nSWBOOT0 (bit 26) = 1, nBOOT0 (bit 27) = 1, nBOOT1 (bit 23) = 1, BFB2 (bit 20) = 0,
  RDP = 0xAA. Setting nSWBOOT0 = 0 hands BOOT0 to the nBOOT0 bit and frees the pad (DS §3.7 p.21);
  then the pin no longer selects the bootloader.
- **PB8 is also SAI1_MCLK_A, I2C1_SCL, FDCAN1_RX** (Table 12). Driven as BOOT0 by another chip, it
  cannot also be the SAI master clock.
- **Floating PB8:** DS note 6 (Table 12) recommends a non-analog mode after startup if unconnected.
- **Bootloader clocks:** 72 MHz from HSI through the PLL; USB from HSI48 with CRS. No crystal
  needed for DFU (AN2606 Table 101 p.233).
- **Interfaces it listens on, all at once** (Table 101 p.233-235): USART1 PA9 TX / PA10 RX,
  USART2 PA2 / PA3, USART3 PC10 / PC11 (all 8 data bits, even parity, 1 stop); I2C2 PC4 SCL / PA8
  SDA, I2C3 PC8 / PC9, I2C4 PC6 / PC7 (slave address 0b1010011x); SPI1 PA4-PA7, SPI2 PB12-PB15
  (slave); USB DFU on PA11 DM / PA12 DP, no external pull-up needed.
- **Selection:** the first interface to see its trigger wins: 0x7F on a USART, the bootloader's
  address on an I2C, the SPI sync, or USB enumeration (Figure 58 p.236). A connected USB host
  enumerates at once, so DFU wins whenever the cable is in. Anything that sends on PA9/PA10 while
  BOOT0 is held can steal the bootloader: a 0x7F byte selects USART1 and DFU never starts.
- **Bootloader from firmware:** jumping to system memory works too; disable peripheral clocks,
  the PLL and interrupts, and clear pending interrupts first (AN2606 p.31). Exit by reset with the
  pattern removed, or the Go command (which leaves bootloader-touched peripherals configured,
  IWDG prescaler at maximum).
- **The bootloader uses** 16 KB of SRAM from 0x20000000; system memory is 28 KB from 0x1FFF0000.

## PA9 and PA10 carry a USB-PD dead-battery side effect

A high level on PA9 turns on a 5.1k pull-down on PB6 (UCPD1_CC1); a high level on PA10 does the same
on PB4 (UCPD1_CC2). Setting PWR_CR3.UCPD1_DBDIS = 1 removes both (DS Table 12 note 5). A UART
idling high on PA9/PA10 therefore loads PB4 and PB6 with 5.1k to ground from reset until firmware
sets that bit.

## Pins

Drafted by Claude from DS12288 Rev 5, 2026-10-06; Chris to ratify. Rows name the pins the
library's designs use; every I/O falls in one of three structures. TT_xx (TT_a): abs max 4.0 V,
operating VDD+0.3 V, no 5 V. FT_xxx (FT, FT_f, FT_u, FT_a): abs max min(VDD, VDDA)+4.0 V, operating
min(min(VDD, VDDA)+3.6, 5.5) V: 5 V tolerant only while the chip is powered, pull-ups and pull-downs
off above 4 V (Table 14 note 4). Each I/O sinks or sources 20 mA abs max, 100 mA for all I/Os
together; injected current -5/0 mA (Table 15).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,16,32,48,64 | VBAT, VDD | power_in | in | -0.3 to 4.0 V abs max | VDD operating 1.71-3.6 V; VBAT 1.55-3.6 V | DS Table 14 p.82; Table 21 |
| 28,29 | VREF+, VDDA | power_in | in | -0.3 to 4.0 V abs max | VDDA 1.62-3.6 V with the ADC; VREF+ no more than 0.4 V over VDDA | DS Table 14 p.82; Table 21 |
| 15,27,31,47,63 | VSS, VSSA | ground | - | 0 V reference | every ground pin within 50 mV of the others | DS Table 14 p.82 |
| 7 | PG10-NRST | logic_io | io | -0.3 to 4.0 V abs max | internal pull-up; reset in and out | DS Table 12; Table 14 |
| 61 | PB8-BOOT0 | logic_io | io | -0.3 to min(VDD,VDDA)+4.0 V abs max | BOOT0 at reset when nSWBOOT0 = 1 (factory); see Boot above | DS Table 12; AN2606 |
| 9,17,23,30 | PC1, PA3, PC5, PB10 | logic_io | io | -0.3 to 4.0 V abs max; VDD+0.3 V operating | TT_a: not 5 V tolerant (skiff: SAI1 SD_A, MCLK, VBUS_SENSE, SCK) | DS Table 12 p.43-47; Table 14 |
| 8 | PC0 | logic_io | io | -0.3 to min(VDD,VDDA)+4.0 V abs max | FT_a, ADC1_IN6 | DS Table 12 p.43 |
| 45,46 | PA11, PA12 | logic_io | io | -0.3 to min(VDD,VDDA)+4.0 V abs max | FT_u: USB D-, D+; the ROM's DFU; D+ pull-up on the die | DS Table 12 p.51 |
| 49,50 | PA13, PA14 | logic_io | io | -0.3 to min(VDD,VDDA)+4.0 V abs max | FT_f: SWDIO, SWCLK | DS Table 12 p.51 |
| 56 | PB3 | logic_io | io | -0.3 to min(VDD,VDDA)+4.0 V abs max | FT: SWO | DS Table 12 p.54 |
| 52,53 | PC10, PC11 | logic_io | io | -0.3 to min(VDD,VDDA)+4.0 V abs max | FT, FT_f: USART3 TX, RX; a ROM bootloader UART | DS Table 12 p.52 |
| 54,55 | PC12, PD2 | logic_io | io | -0.3 to min(VDD,VDDA)+4.0 V abs max | FT: UART5 TX (AF5), RX (AF5); not a bootloader interface (AN2606) | DS Table 12 p.52-53 |
| 39,40,41 | PC7, PC8, PC9 | logic_io | io | -0.3 to min(VDD,VDDA)+4.0 V abs max | FT_f: PC8/PC9 I2C3 SCL/SDA (a bootloader I2C) | DS Table 12 p.49-50 |
| 58,62 | PB5, PB9 | logic_io | io | -0.3 to min(VDD,VDDA)+4.0 V abs max | FT_f: SAI1 SD_B, FS_A | DS Table 12 p.54-55 |
| 43,44 | PA9, PA10 | logic_io | io | -0.3 to min(VDD,VDDA)+4.0 V abs max | USART1, a bootloader UART; high turns on PB6/PB4 dead-battery pull-downs (above) | DS Table 12 note 5 |
| * | (all other pins) | logic_io | io | -0.3 to 4.0 V abs max (TT) or min(VDD,VDDA)+4.0 V (FT) | read the pin's type in DS Table 12 before trusting a 5 V signal | DS Table 12; Table 14 |
