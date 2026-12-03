# ESP32-S3-WROOM-1U-N16R8 — Espressif ESP32-S3R8 module, 16 MB quad flash, 8 MB octal PSRAM, U.FL antenna connector, 18 x 19.2 mm

- datasheet: datasheet.pdf — ESP32-S3-WROOM-1 & WROOM-1U Datasheet v1.8 (espressif.com, English)
- package: SMD module 18.0 x 19.2 mm, 40 castellated pads + 1 ground pad (9 thermal
  pads in a 3x3 grid, all numbered 41); filed footprint WIRELM-SMD_ESP32-S3-WROOM-1U
- supply pin: 2 (3V3)
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against pp.3, 11-13, 27, 41, 45-46.

Sources: "p.3" = Table 1-2 ordering (N16R8: 16 MB quad flash, 8 MB octal PSRAM, -40 to 65 C);
"p.11-12" = Table 3-1 Pin Definitions; "p.13" = Table 4-1 strapping defaults; "p.27" = Tables
6-1 Absolute Maximum Ratings, 6-2 Recommended Operating Conditions, 6-3 DC Characteristics;
"p.41" = peripheral schematic (EN RC delay); "p.45-46" = Figures 11-1, 11-2 land patterns.

Same pins as ESP32-S3-WROOM-1-N16R8 (C2913202, the esp32s3-wroom-core block's module): Table
3-1 is one table for both, and the filed symbols match pin for pin. Land pattern (Figures 11-1
and 11-2): every pad the two share sits in the same place relative to the pad field (pad rows
17.5 mm apart centre to centre, 1.27 mm pitch, 1.5 x 0.9 mm pads, the 3.7 mm 3x3 ground grid);
the filed footprints agree to the micron, pads 1-41 at identical coordinates. The difference is
the body: the WROOM-1 runs 7.49 mm past pad 1's row towards its PCB antenna (25.5 mm long), the
1U only 1.19 mm (19.2 mm long), so the 1U is the WROOM-1 with 6.3 mm and the keep-out zone cut
off the top. A board laid out for the WROOM-1 takes the 1U on the same pads; the 1U needs no
antenna keep-out, only a path for the U.FL pigtail (connector compatible with Hirose U.FL,
I-PEX MHF I, Amphenol AMC; p.43).

N16R8 specifics: octal PSRAM takes IO35, IO36 and IO37 (Table 3-1 note b): not available on
this module. 65 C maximum ambient (not 85). Strapping pins: IO0 (weak pull-up, boot mode),
IO46 (weak pull-down, boot mode and ROM print), IO45 (weak pull-down, VDD_SPI voltage: keep it
low at reset with this 3.3 V flash), IO3 (floating, JTAG source). IO19/IO20 are USB D-/D+.

Capacitors (p.41): 22 uF and 0.1 uF on 3V3 at the module, EN RC delay R = 10 kohm, C = 1 uF;
the library has all three at 25 V or more (22 uF only at 25 V, CL31A226KAHNNNE).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | GND | ground | - | 0 V | | p.11 |
| 2 | 3V3 | power_in | in | -0.3 to 3.6 V abs max | operating 3.0 to 3.6 V (3.3 typ); supply must deliver 0.5 A; Wi-Fi TX peaks 355 mA (802.11b 20.5 dBm) | p.11; p.27; p.28 |
| 3 | EN | logic_in | in | -0.3 to 3V3+0.3 | high = on, low = chip off; do not float; reset release at 0.75 x VDD; RC delay 10k / 1 uF | p.11; p.27; p.41 |
| 4-11 | IO4-IO18 | logic_io | io | -0.3 to 3V3+0.3 | IO4, IO5, IO6, IO7, IO15, IO16, IO17, IO18 in pin order; VIH 0.75 x VDD, VIL 0.25 x VDD; 40 mA source / 28 mA sink typ at drive 3; 45 kohm weak pulls | p.11; p.27 |
| 12 | IO8 | logic_io | io | -0.3 to 3V3+0.3 | ADC1_CH7, TOUCH8 | p.11; p.27 |
| 13 | IO19 | logic_io | io | -0.3 to 3V3+0.3 | USB D- | p.11; p.27 |
| 14 | IO20 | logic_io | io | -0.3 to 3V3+0.3 | USB D+ | p.11; p.27 |
| 15 | IO3 | logic_io | io | -0.3 to 3V3+0.3 | strapping (JTAG source), floating by default | p.11; p.13 |
| 16 | IO46 | logic_io | io | -0.3 to 3V3+0.3 | strapping (boot mode, ROM print), weak pull-down | p.11; p.13 |
| 17-23 | IO9-IO21 | logic_io | io | -0.3 to 3V3+0.3 | IO9, IO10, IO11, IO12, IO13, IO14, IO21 in pin order | p.11; p.27 |
| 24,25 | IO47, IO48 | logic_io | io | -0.3 to 3V3+0.3 | 3.3 V on this module (1.8 V only on R16V parts) | p.11 |
| 26 | IO45 | logic_io | io | -0.3 to 3V3+0.3 | strapping (VDD_SPI voltage), weak pull-down: hold low at reset | p.11; p.13 |
| 27 | IO0 | logic_io | io | -0.3 to 3V3+0.3 | strapping (boot mode), weak pull-up; low at reset = download | p.11; p.13 |
| 28-30 | IO35-IO37 | nc | - | - | taken by the octal PSRAM on N16R8; leave unconnected | p.12 note b |
| 31-35 | IO38-IO42 | logic_io | io | -0.3 to 3V3+0.3 | IO38, IO39 (MTCK), IO40 (MTDO), IO41 (MTDI), IO42 (MTMS) | p.12; p.27 |
| 36 | RXD0 | logic_io | io | -0.3 to 3V3+0.3 | U0RXD, GPIO44 | p.12 |
| 37 | TXD0 | logic_io | io | -0.3 to 3V3+0.3 | U0TXD, GPIO43 | p.12 |
| 38 | IO2 | logic_io | io | -0.3 to 3V3+0.3 | ADC1_CH1 | p.12 |
| 39 | IO1 | logic_io | io | -0.3 to 3V3+0.3 | ADC1_CH0 | p.12 |
| 40 | GND | ground | - | 0 V | | p.12 |
| 41 | GND | ground | - | 0 V | EPAD, 3x3 grid of thermal pads with vias (Figure 11-2) | p.12; p.46 |
