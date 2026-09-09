# ESP32-WROOM-32E-N4 — Wi-Fi/BT SoC module, 39-pad SMD (LCSC C701341)

- datasheet: datasheet.pdf — Espressif ESP32-WROOM-32E & ESP32-WROOM-32UE Datasheet, Revision V2.1
- package: WIFI-SMD_ESP32-WROOM-32E (38 numbered edge pads + pad 39, a 9-island GND thermal pad group under the shield)
- supply pin: 2 (3V3)
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| * | — | logic_io | in/out | -0.3 to VDD+0.3 | Common GPIO absolute maximum (every digital I/O pin unless noted otherwise): VIH max = VDD+0.3, VIL min = -0.3. Output pins additionally swing 0 to VDD, push-pull (VOH >= 0.8×VDD at IOH; VOL <= 0.1×VDD at IOL). Internal weak pull resistors, where enabled, are ~45 kΩ typ. | Table 15 (DC Characteristics) §6.3 p.28-29 |
| 1,15,38 | GND | ground | - | 0 V | Edge ground pads. | Table 3 §3.2 p.11 |
| 2 | 3V3 | power_in | in | -0.3 to 3.6 V abs max | Module supply, resolves as VDD. Recommended operating 3.0-3.6 V, typ 3.3 V; external supply should source >=0.5 A. Current draw: 239 mA avg / 379 mA peak during 802.11b 1 Mbps TX burst (worst case of the modes tabulated); RX active ~112-118 mA. | Table 13 §6.1 p.28 (abs max); Table 14 §6.2 p.28 (operating, supply current); Table 16 §6.4 p.29 (peak/avg current) |
| 3 | EN | logic_in | in | -0.3 to VDD+0.3 | CHIP_PU. High: chip enabled; low: chip shut down. Do not leave floating (board: 10k/100nF RC to VDD). Reset release threshold VIH_nRST = 0.75×VDD to VDD+0.3; shutdown threshold VIL_nRST <= 0.6 V. | Table 3 §3.2 p.11 (function); Table 15 §6.3 p.29 (VIH_nRST/VIL_nRST) |
| 4 | SENSOR_VP | logic_in | in | -0.3 to VDD+0.3 | GPIO36, ADC1_CH0, RTC_GPIO0. Input-only (no output driver) — see `*` row. Not used in this design. | Table 3 §3.2 p.11 |
| 5 | SENSOR_VN | logic_in | in | -0.3 to VDD+0.3 | GPIO39, ADC1_CH3, RTC_GPIO3. Input-only. Not used in this design. | Table 3 §3.2 p.11 |
| 6 | IO34 | logic_in | in | -0.3 to VDD+0.3 | GPIO34, ADC1_CH6, RTC_GPIO4. Input-only. Not used in this design. | Table 3 §3.2 p.11 |
| 7 | IO35 | analog_in | in | -0.3 to VDD+0.3 (survive) | GPIO35, ADC1_CH7, RTC_GPIO5. Input-only. Board: 100k/10k divider off 24 V rail (nominal ~2.18 V at the pin) with a 1N4148 clamp to 3V3. ADC input range should stay inside Table 15 DC characteristics; per the ADC notes, atten=3 readings above ~2450 mV are less accurate. | Table 3 §3.2 p.11 (function, input-only); Table 15 §6.3 p.28 (abs max); Table 10 §5.3.1 p.25 (ADC input range note) |
| 8 | IO32 | logic_io | io | -0.3 to VDD+0.3 | GPIO32, XTAL_32K_P, ADC1_CH4, TOUCH9, RTC_GPIO9. Board: pulled to GND through an external 10k. | Table 3 §3.2 p.11 |
| 9 | IO33 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO33, XTAL_32K_N, ADC1_CH5, TOUCH8, RTC_GPIO8. Not used in this design. | Table 3 §3.2 p.11 |
| 10 | IO25 | logic_out | out | 0 to VDD, push-pull | GPIO25, DAC_1, ADC2_CH8, RTC_GPIO6, EMAC_RXD0. Drives a 74HCT244 input; net has a 100k pulldown. | Table 3 §3.2 p.11 (function); Table 15 §6.3 p.28-29 (VOH/VOL, IOH/IOL) |
| 11 | IO26 | logic_out | out | 0 to VDD, push-pull | GPIO26, DAC_2, ADC2_CH9, RTC_GPIO7, EMAC_RXD1. Drives a 74HCT244 input; net has a 100k pulldown. | Table 3 §3.2 p.11 (function); Table 15 §6.3 p.28-29 |
| 12 | IO27 | logic_out | out | 0 to VDD, push-pull | GPIO27, ADC2_CH7, TOUCH7, RTC_GPIO17, EMAC_RX_DV. Drives a 74HCT244 input; net has a 100k pulldown. | Table 3 §3.2 p.11 (function); Table 15 §6.3 p.28-29 |
| 13 | IO14 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO14, ADC2_CH6, TOUCH6, RTC_GPIO16, MTMS, HSPICLK, HS2_CLK, SD_CLK, EMAC_TXD2. Not used in this design. | Table 3 §3.2 p.11 |
| 14 | IO12 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO12, strapping pin (MTDI): sets VDD_SDIO internal LDO voltage at reset, default pull-down (0 = 3.3 V flash voltage). Do not force high through a low-impedance path at reset unless the flash needs 1.8 V. Not used in this design. | Table 3 §3.2 p.11 (function); Table 4 §4 p.13 (strapping default) |
| 16 | IO13 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO13, ADC2_CH4, TOUCH4, RTC_GPIO14, MTCK, HSPID, HS2_DATA3, SD_DATA3, EMAC_RX_ER. Not used in this design. | Table 3 §3.2 p.11 |
| 17-22 | NC | nc | - | — | GPIO6-GPIO11 on the embedded chip are wired to the SPI flash integrated on the module and are not led out to any pad — there is no pad to use for the flash bus. These six pads are true no-connects. | Table 3 §3.2 p.11-12, footnote 2 |
| 23 | IO15 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO15, strapping pin (MTDO): controls U0TXD printing at boot, default pull-up. ADC2_CH3, TOUCH3, RTC_GPIO13, HSPICS0, HS2_CMD, SD_CMD, EMAC_RXD3. Not used in this design. | Table 3 §3.2 p.11 (function); Table 4 §4 p.13 (strapping default) |
| 24 | IO2 | logic_out | out | 0 to VDD, push-pull | GPIO2, strapping pin (chip boot mode, with GPIO0): default pull-down; must read low or floating at reset for SPI Boot Mode (any value is actually allowed once GPIO0=1). Drives a 74HCT244 input; net has a 100k pulldown, consistent with the strap's own default. ADC2_CH2, TOUCH2, RTC_GPIO12, HSPIWP, HS2_DATA0, SD_DATA0. | Table 3 §3.2 p.11 (function); Table 4 §4 p.13, Table 6 §4.1 p.14 (boot mode strapping) |
| 25 | IO0 | logic_in | in | -0.3 to VDD+0.3 | GPIO0, strapping pin (chip boot mode, with GPIO2): default pull-up (=1, SPI Boot Mode); pulled low (=0) with GPIO2 also low selects Joint Download Boot Mode. Board: external pull-up + button to GND, matching the strap's default. ADC2_CH1, TOUCH1, RTC_GPIO11, CLK_OUT1, EMAC_TX_CLK. | Table 3 §3.2 p.11 (function); Table 4 §4 p.13, Table 6 §4.1 p.14 (boot mode strapping) |
| 26 | IO4 | logic_out | out | 0 to VDD, push-pull | GPIO4, ADC2_CH0, TOUCH0, RTC_GPIO10, HSPIHD, HS2_DATA1, SD_DATA1, EMAC_TX_ER. Drives a 74HCT244 input; net has a 100k pulldown. | Table 3 §3.2 p.11 (function); Table 15 §6.3 p.28-29 |
| 27 | IO16 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO16, HS1_DATA4, U2RXD, EMAC_CLK_OUT. On R2 (embedded-PSRAM) variants this pin is dedicated to PSRAM and unusable as GPIO — N4 has no PSRAM, so it is a free GPIO here. Not used in this design. | Table 3 §3.2 p.11-12, footnote 3 |
| 28 | IO17 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO17, HS1_DATA5, U2TXD, EMAC_CLK_OUT_180. Not used in this design. | Table 3 §3.2 p.12 |
| 29 | IO5 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO5, strapping pin (timing of SDIO slave, with MTDO): default pull-up. VSPICS0, HS1_DATA6, EMAC_RX_CLK. Not used in this design. | Table 3 §3.2 p.12 (function); Table 4 §4 p.13 (strapping default) |
| 30 | IO18 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO18, VSPICLK, HS1_DATA7. Not used in this design. | Table 3 §3.2 p.12 |
| 31 | IO19 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO19, VSPIQ, U0CTS, EMAC_TXD0. Not used in this design. | Table 3 §3.2 p.12 |
| 32 | NC | nc | - | — | No-connect; not associated with any chip signal (no footnote in the datasheet's pin table, unlike pins 17-22). | Table 3 §3.2 p.12 |
| 33 | IO21 | logic_out | out | 0 to VDD, push-pull | GPIO21, VSPIHD, EMAC_TX_EN. Drives a 74HCT244 input; net has a 100k pulldown. | Table 3 §3.2 p.12 (function); Table 15 §6.3 p.28-29 |
| 34 | RXD0 | logic_in | in | -0.3 to VDD+0.3 | GPIO3, U0RXD, CLK_OUT2. To header (UART RX into the module). | Table 3 §3.2 p.12 |
| 35 | TXD0 | logic_out | out | 0 to VDD, push-pull | GPIO1, U0TXD, CLK_OUT3, EMAC_RXD2. To header (UART TX out of the module). | Table 3 §3.2 p.12 (function); Table 15 §6.3 p.28-29 |
| 36 | IO22 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO22, VSPIWP, U0RTS, EMAC_TXD1. Not used in this design. | Table 3 §3.2 p.12 |
| 37 | IO23 | logic_io | in/out | -0.3 to VDD+0.3 | GPIO23, VSPID, HS1_STROBE. Not used in this design. | Table 3 §3.2 p.12 |
| 39 | GND | ground | - | 0 V | Exposed thermal/ground pad under the shield — 9 stitched copper islands in the filed footprint, one net. Not in the datasheet's 38-row pin table by number, but labeled "39 GND" on the pin-layout figure; the filed symbol carries it as pin 39, matching the footprint's 9 pads all numbered 39. | Figure 3 (Pin Layout) §3.1 p.10; footprint pad numbering, part.json |

Notes:
- The datasheet's own pin table (Table 3, §3.2, p.11) states "the module has 38 pins" and only lists 1-38; pad 39 (GND) is documented graphically (Figure 3, p.10) and in the recommended land pattern (Figure 13, p.43, "via for thermal pad"), not as a table row. No numbering conflict was found — the filed symbol (pins 1-39) and the filed footprint (pads 1-38 plus nine pads all numbered 39) both agree with the datasheet figures.
- GPIO6-GPIO11 (SPI flash pins) do not appear anywhere in this module's pinout; they are internal to the chip-to-flash connection and are never exposed on a pad (Table 3 footnote 2, p.12). There is no flash pad on this module to avoid using — the "must not be used" flash pins simply aren't brought out.
