# HT1621B — Holtek RAM-mapped 32x4 LCD controller/driver, 48-pin LQFP

- datasheet: datasheet.pdf — Holtek HT1621/1621G, Rev 3.30, January 05, 2024
- package: 48 LQFP-A (7 x 7 mm)
- supply pin: 9 (VDD)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. VDD 2.4 to 5.2 V operating. In the 48 LQFP, SEG27 is pin 20 and SEG28 is pin 21 (out of order, the datasheet's own note); the filed symbol has it right. Pin functions are from the Pad Description (die pads 1-16 carry the same functions as LQFP pins 1-16).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | CS# | logic_in | in | -0.3 to VDD+0.3 | chip select, active low; high disables and resets the serial interface; pull-high RPH 120 kOhm typ at 3 V; VIL 1.0 V max, VIH 4.0 V min at 5 V | Pin Assignment p.2; Pad Description p.4; Abs. Max. p.5; D.C. Characteristics p.5 |
| 2 | RD# | logic_in | in | -0.3 to VDD+0.3 | read clock, data out on falling edge; pull-high | Pin Assignment p.2; Pad Description p.4; Abs. Max. p.5 |
| 3 | WR# | logic_in | in | -0.3 to VDD+0.3 | write clock, data latched on rising edge; pull-high | Pin Assignment p.2; Pad Description p.4; Abs. Max. p.5 |
| 4 | DATA | logic_io | io | 0 to VDD | serial data in/out with pull-high; IOL 1.3 mA min at VOL 0.5 V, IOH -0.9 mA min at VOH 4.5 V (VDD 5 V); survives -0.3 to VDD+0.3 | Pin Assignment p.2; Pad Description p.4; Abs. Max. p.5; D.C. Characteristics p.5 |
| 5 | VSS | ground | - | 0 V | ground | Pin Assignment p.2; Pad Description p.4 |
| 6 | OSCO | analog_out | out | 0 to VDD | 32.768 kHz crystal; leave open with the on-chip RC oscillator | Pad Description p.4 |
| 7 | OSCI | analog_in | in | -0.3 to VDD+0.3 | 32.768 kHz crystal, or external clock in; leave open with the on-chip RC oscillator | Pad Description p.4; Abs. Max. p.5 |
| 8 | VLCD | power_in | in | VDD abs max | LCD drive voltage input; must be equal to or lower than VDD (usually a pot from VDD) | Pad Description p.4; Application p.12 |
| 9 | VDD | power_in | in | 5.5 V abs max; 2.4 to 5.2 V operating | supply, VSS-0.3 to VSS+5.5 V abs max; IDD 600 uA max at 5 V, RC oscillator | Abs. Max. p.5; D.C. Characteristics p.5 |
| 10 | IRQ# | logic_od | out | 0 to VDD | time base / WDT overflow flag, NMOS open drain; IOL 1.3 mA min at 0.5 V (VDD 5 V) | Pad Description p.4; D.C. Characteristics p.5 |
| 11,12 | BZ, BZ# | logic_out | out | 0 to VDD | 2 or 4 kHz tone output pair (drive a piezo across them); IOH -0.9 mA min, IOL 1.3 mA min at 5 V | Pad Description p.4; D.C. Characteristics p.5 |
| 13-16 | COM0-COM3 | analog_out | out | 0 to VLCD | LCD common outputs, multi-level bias from VLCD; source 120 / sink 150 uA min at 5 V | Pin Assignment p.2; Pad Description p.4; D.C. Characteristics p.5 |
| 17-48 | SEG31-SEG0 | analog_out | out | 0 to VLCD | LCD segment outputs (17 SEG31, 18 SEG30, 19 SEG29, 20 SEG27, 21 SEG28, 22 SEG26 ... 48 SEG0); source 70 / sink 120 uA min at 5 V | Pin Assignment p.2; Pad Description p.4; D.C. Characteristics p.5 |
