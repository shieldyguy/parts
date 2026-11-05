# TP4054-42-SOT25R — Top Power 4.2 V single-cell Li-ion linear charger, up to 800 mA, SOT-23-5

- datasheet: datasheet.pdf — NanJing Top Power ASIC Corp. linear Li-ion charger datasheet (Chinese); no document number, revision or date printed
- package: SOT-23-5
- supply pin: 4 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pages cited as printed.
The abs max list prints the CHRG line with its overbarred name dropped ("·   ：-0.3V～10V"); by elimination it is CHRG.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | CHRG# | logic_od | out | -0.3 to 10 | open-drain charge status: strong pull-down while charging, about 20 uA weak pull-down when done (AC present), high-Z in UVLO; VCHRG 0.5 V max at 5 mA | Pin functions p.6; Abs. max. p.2; Elec. char. p.3 |
| 2 | GND | ground | - | 0 V (reference) | ground | Pin functions p.6 |
| 3 | BAT | power_out | out | -0.3 to 7 | charge current output, float 4.158-4.242 V (4.2 V); BAT current 800 mA abs max, short circuit continuous; trickle below 2.9 V; under 2 uA drain with VCC removed | Pin functions p.6; Abs. max. p.2; Elec. char. p.3 |
| 4 | VCC | power_in | in | -0.3 to 10 | input supply, 4.0 to 9.0 V operating; UVLO 3.4-3.8 V rising; bypass with 1 uF min | Pin functions p.6; Abs. max. p.2; Elec. char. p.3 |
| 5 | PROG | analog_in | in | -0.3 to VCC+0.3 | charge current set (RPROG to GND, IBAT = 1000 V / RPROG), monitor (1 V in CC mode) and shutdown (float it); pin current 800 uA abs max | Pin functions p.6; Abs. max. p.2; Elec. char. p.3 |
