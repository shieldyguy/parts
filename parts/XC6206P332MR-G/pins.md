# XC6206P332MR-G — Torex 3.3 V 200 mA CMOS LDO, 6 V max input, SOT-23

- datasheet: datasheet.pdf — Torex XC6206 series, ETR0305_004b (revision 004b)
- package: SOT-23 (MR)
- supply pin: 3 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | GND | ground | - | 0 V (reference) | VSS, ground | Pin Assignment p.2 |
| 2 | Vout | power_out | out | 3.234 to 3.366 | 3.3 V ±2 % (accuracy code 2); IOUTMAX 200 mA; abs max VSS-0.3 to VIN+0.3 V, IOUT 500 mA (= Pd / (VIN-VOUT)); foldback current limit | Pin Assignment p.2; Abs. Max. Ratings p.3; Elec. Char. Chart p.5 |
| 3 | Vin | power_in | in | 7 V abs max | input, 1.8 to 6.0 V operating; IDD 3.0 uA max; Pd 250 mW (SOT-23) | Pin Assignment p.2; Abs. Max. Ratings p.3; Elec. Char. p.4 |
