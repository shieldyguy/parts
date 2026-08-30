# CH32X035G8U6 — WCH RISC-V4C 48 MHz MCU, 62 KB flash, 20 KB RAM, USB FS + PD, QFN28

- datasheet: datasheet.pdf — WCH CH32X035 Datasheet V2.2 (CH32X035DS0), copied from
  ~/Desktop/shieldy/Dev-Embedded/wch/docs
- package: QFN28 4x4 mm, 0.4 mm pitch. Pin numbers are the QFN28 column of DS Table 2-1
  (pp.15-17); the exposed pad is GND, which the datasheet numbers 0 and the filed symbol
  (part.json) numbers 29. Circuit files use 29.
- supply pin: 2 (VDD)
- extracted: 2026-08-30

Drafted by Claude from the datasheet, 2026-08-30; Chris to ratify.

Sources: "DS Table 3-1 p.23" = absolute maximum ratings; "DS Table 3-2 p.24" = operating
conditions; "DS Table 3-13 p.27" = GPIO static characteristics; "DS Table 3-20 p.33" = USB
I/O; "DS Table 2-1 note N" = the numbered notes under the pin table, p.18.

Every I/O pin is one structure: abs max -0.3 to VDD+0.3 V, so nothing is 5 V tolerant
beyond what VDD allows. At VDD = 5 V a 5 V signal is fine; at VDD = 3.3 V it is not.
GPIO drive ±8 mA nominal (p.27); abs max 40 mA sink / 30 mA source per pin, 150 mA total
VDD, 200 mA total GND (Table 3-1).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 2 | VDD | power_in | in | -0.3 to 6.0 V abs max | operating 2.0-5.5 V; 3.0-5.3 V with USB or PD enabled; 2.5-5.5 V with ADC | DS Table 3-1 p.23; DS Table 3-2 p.24 |
| 29 | GND | ground | - | 0 V reference | exposed pad (datasheet pin 0) | DS Table 2-1 p.15 |
| 26 | PC16 / UDM | logic_io | io | -0.3 to VDD+0.3 V abs max | USB D-; also I2C SDA/SCL remap (needs external pull-up when used as I2C, note 9). PC11 is bonded to this pin in QFN28 | DS Table 3-1 p.23; DS Table 2-1 p.16 notes 4, 9 |
| 27 | PC17 / UDP | logic_io | io | -0.3 to VDD+0.3 V abs max | USB D+; BOOT detect: high at power-up enters the bootloader (note 8), so a 1.5 k pull-up here is the ISP path. PC10 bonded in QFN28 | DS Table 3-1 p.23; DS Table 2-1 p.16 notes 4, 8 |
| 28 | PC14 / CC1 | logic_io | io | -0.3 to VDD+0.3 V abs max | USB PD CC1 when the PD PHY is used; plain GPIO otherwise | DS Table 3-1 p.23; DS Table 2-1 p.17 |
| 1 | PC15 / CC2 | logic_io | io | -0.3 to VDD+0.3 V abs max | USB PD CC2 when the PD PHY is used; plain GPIO otherwise | DS Table 3-1 p.23; DS Table 2-1 p.17 |
| 16 | PB1 / PB5 | logic_io | io | -0.3 to VDD+0.3 V abs max | PB1 and PB5 are shorted inside the package on G8U6: configure only one of them (note 5). ADC A9 | DS Table 2-1 p.16 note 5 |
| 25 | PC18 / DIO | logic_io | io | -0.3 to VDD+0.3 V abs max | debug DIO; free GPIO when not debugging | DS Table 2-1 p.16 |
| 24 | PC19 / DCK | logic_io | io | -0.3 to VDD+0.3 V abs max | debug DCK; free GPIO when not debugging | DS Table 2-1 p.17 |
| 3,4,5,6,7,8,9,10,11,12,13 | PC0, PC3, PA0-PA7, PB0 | logic_io | io | -0.3 to VDD+0.3 V abs max | GPIO with ADC channels (A10, A13, A0-A8); VIH 2.4 V min at VDD 5 V, 1.8 V at 3.3 V; VIL 1.1 / 0.7 V max | DS Table 3-1 p.23; DS Table 3-13 p.27 |
| * | (all other pins) | logic_io | io | -0.3 to VDD+0.3 V abs max | PB3, PB4, PB6-PB12: GPIO, timers, USART1/3/4; same input/output figures as above | DS Table 3-1 p.23; DS Table 3-13 p.27 |
