# 78L12G-AB3-R — UTC 12 V 100 mA positive linear regulator, SOT-89

- datasheet: datasheet.pdf — UTC 78LXX, QW-R101-001, Rev R, 2014
- package: SOT-89 (AB3 pin assignment: 1 O, 2 G, 3 I; the AB3-C variant is different)
- supply pin: 3 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Revision is the letter after the dot in the footer document number (QW-R101-001.R).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VOUT | power_out | out | 11.4 to 12.6 V | 12.0 V typ; 11.52 to 12.48 V at 25 C; IOUT 100 mA abs max; dropout 1.7 V typ, so VIN 14.5 V min for regulation; Co 0.1 uF in the test circuit | Ordering Information p.1; Abs. Max. Ratings p.3; 78L12 Electrical Characteristics p.5 |
| 2 | GND | ground | - | 0 V | ground; IQ 6 mA max | Ordering Information p.1; Electrical Characteristics p.5 |
| 3 | VIN | power_in | in | 35 V abs max | VIN abs max 35 V for VOUT 10 to 18 V; PD 350 mW (SOT-89); TJ 150 C max; C1 0.33 uF in the test circuit | Ordering Information p.1; Abs. Max. Ratings p.3 |
