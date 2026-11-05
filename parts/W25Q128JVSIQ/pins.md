# W25Q128JVSIQ — Winbond 128 Mbit 3 V serial NOR flash, Dual/Quad SPI, 133 MHz, SOIC-8 208 mil

- datasheet: datasheet.pdf — Winbond W25Q128JV, Revision J, April 25, 2024
- package: SOIC 208-mil (S)
- supply pin: 8 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pages are the sheet's printed page numbers (PDF page minus one). VCC 2.7 to 3.6 V; not 5 V tolerant on any pin. The IQ ordering option ships with QE=1 fixed: pins 3 and 7 are IO2/IO3 and the /WP and /HOLD functions are disabled, so they must not float in single/dual SPI use (pull them up).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | CS# | logic_in | in | -0.6 to VCC+0.4 | chip select, active low; transient -2.0 to VCC+2.0 for under 20 ns; VIL 0.3 VCC max, VIH 0.7 VCC min | §3.3 p.5; §9.1 p.60; §9.4 p.62 |
| 2 | DO | logic_io | io | 0 to VCC | data out (IO1 in dual/quad); VOL 0.2 V max / VOH VCC-0.2 min at 100 uA; survives -0.6 to VCC+0.4 | §3.3 p.5; §9.1 p.60; §9.4 p.62 |
| 3 | IO2 | logic_io | io | 0 to VCC | /WP or IO2; IO2 on this IQ part (QE=1 factory fixed); survives -0.6 to VCC+0.4 | §3.3 p.5; §7.1.4 p.15; §9.1 p.60 |
| 4 | GND | ground | - | 0 V | ground | §3.3 p.5 |
| 5 | DI | logic_io | io | 0 to VCC | data in (IO0 in dual/quad); survives -0.6 to VCC+0.4 | §3.3 p.5; §9.1 p.60 |
| 6 | CLK | logic_in | in | -0.6 to VCC+0.4 | serial clock, 133 MHz max at VCC 3.0 to 3.6 V (104 MHz at 2.7 to 3.0 V) | §3.3 p.5; §9.1 p.60; §9.2 p.60 |
| 7 | IO3 | logic_io | io | 0 to VCC | /HOLD or /RESET or IO3; IO3 on this IQ part (QE=1 factory fixed); survives -0.6 to VCC+0.4 | §3.3 p.5; §7.1.4 p.15; §9.1 p.60 |
| 8 | VCC | power_in | in | -0.6 to 4.6 V | 2.7 to 3.6 V operating; read current 15 mA max, standby 60 uA max, power-down 20 uA max; ESD 2000 V HBM | §9.1 p.60; §9.2 p.60; §9.4 p.62 |
