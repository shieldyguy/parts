# STM32G474RBT3 — Arm Cortex-M4F 170 MHz MCU, 128 Kbyte flash, 128 Kbyte RAM, LQFP64

- datasheet: datasheet.pdf — ST DS12288 Rev 5, October 2020 (via LCSC's mirror of C1235414).
  Covers STM32G474xB/xC/xE in every package; LQFP64 numbers read from the "LQFP64" column of
  Table 12 (pin definition), and they match the filed symbol.
- package: LQFP64, 10 x 10 mm, 0.5 mm pitch
- extracted: 2026-09-30 — boot and bootloader facts only. The per-pin electrical table is not
  written yet.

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
