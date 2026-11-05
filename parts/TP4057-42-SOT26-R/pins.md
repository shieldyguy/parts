# TP4057-42-SOT26-R — Top Power 500 mA linear Li-ion charger, 4.2 V float, SOT-23-6

- datasheet: datasheet.pdf — NanJing Top Power ASIC Corp. (Chinese-language sheet), no revision printed; PDF created 2009-05-12
- package: SOT-23-6
- supply pin: 4 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. The sheet prints no revision or date anywhere; the date above is the PDF's creation metadata. VCC 4.0 to 9.0 V operating. Charge current IBAT = 1000 V / RPROG (100 mA at 10 kOhm, 500 mA at 1.6 kOhm); 2.9 V trickle threshold.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | CHRG | logic_od | out | -0.3 to 10 V | charge status, open drain: pulled low while charging, high-Z otherwise; VOL 0.6 V max at 5 mA; leakage 1 uA max | Pin Functions p.5; Abs. Max. p.2; Electrical Characteristics p.3 |
| 2 | GND | ground | - | 0 V | ground | Pin Functions p.5 |
| 3 | BAT | power_out | out | -4.2 to 7 V | charge current output to the cell, regulates to 4.2 V (4.158 to 4.242 V); abs max -4.2 to 7 V (reverse-battery protected); BAT pin current 500 mA abs max, short to GND continuous; sheet asks for 10 uF on BAT | Pin Functions p.5; Abs. Max. p.2; Electrical Characteristics p.3; Test Notes p.12 |
| 4 | VCC | power_in | in | -0.3 to 9 V | supply, 4.0 to 9.0 V operating (4.6 V best for heat); UVLO 3.6 V typ rising; bypass with 1 uF or more | Pin Functions p.5; Abs. Max. p.2; Electrical Characteristics p.3; Test Notes p.12 |
| 5 | STDBY | logic_od | out | 0 to 10 V | charge-complete status, open drain: pulled low when charging is done, high-Z otherwise; VOL 0.6 V max at 5 mA; no abs max printed for STDBY (CHRG is -0.3 to 10 V, taken here as the like pin) | Pin Functions p.5; Electrical Characteristics p.3 |
| 6 | PROG | analog_in | in | -0.3 to VCC+0.3 | charge current set: RPROG to GND, held at 1.0 V in constant-current mode; float it (internal 2.5 uA pull-up) to shut down; PROG pin current 800 uA abs max | Pin Functions p.5; Abs. Max. p.2; Electrical Characteristics p.3 |
