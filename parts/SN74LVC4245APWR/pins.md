# SN74LVC4245APWR — TI octal bus transceiver and 3.3 V to 5 V level shifter, 3-state

- datasheet: datasheet.pdf — TI SCAS375H, March 1994, revised March 2005
- package: TSSOP-24 (PW)
- supply pin: 1 (VCCA), 23 (VCCB)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VCCA | power_in | in | -0.5 to 6.5 | A-port and control supply, 4.5 to 5.5 V operating; ±100 mA through each VCCA or GND | Pinout p.1; Abs. Max. (VCCA) p.2; Rec. Op. Cond. p.3 |
| 2 | DIR | logic_in | in | -0.5 to 6 | direction: L = B data to A bus, H = A to B; referenced to VCCA, VIH 2 V / VIL 0.8 V | Pinout p.1; Function table p.1; Abs. Max. p.2; Rec. Op. Cond. p.3 |
| 3-10 | A1-A8 | logic_io | io | -0.5 to VCCA+0.5 | A port (5 V side); as output swings 0 to VCCA; abs max limited to 6 V; IO ±50 mA, IOH/IOL ±24 mA operating; IIK/IOK -50 mA | Pinout p.1; Abs. Max. (VCCA) p.2; Rec. Op. Cond. p.3 |
| 11,12,13 | GND | ground | - | 0 V (reference) | ground | Pinout p.1 |
| 14-21 | B8-B1 | logic_io | io | -0.5 to VCCB+0.5 | B port (3.3 V side), B8 at 14 down to B1 at 21; as output swings 0 to VCCB; abs max limited to 4.6 V; IO ±50 mA; IOH -24 mA at VCCB 3 V | Pinout p.1; Abs. Max. (VCCB) p.3; Rec. Op. Cond. p.3 |
| 22 | OE# | logic_in | in | -0.5 to 6 | output enable, active low; H isolates both buses; referenced to VCCA | Pinout p.1; Function table p.1; Abs. Max. p.2 |
| 23,24 | VCCB | power_in | in | -0.5 to 4.6 | B-port supply, 2.7 to 3.6 V operating; ±100 mA through VCCB or GND | Pinout p.1; Abs. Max. (VCCB) p.3; Rec. Op. Cond. p.3 |
