# 78L05G-AB3-R — UTC 5 V 100 mA three-terminal positive regulator, SOT-89

- datasheet: datasheet.pdf — UTC 78LXX, doc QW-R101-001.R (Rev R, read from the doc-number suffix UTC uses for its revision letter), copyright 2014
- package: SOT-89 (AB3, pin assignment O G I)
- supply pin: 3 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT | power_out | out | 4.75 to 5.25 | VOUT 5.0 V typ (4.80-5.20 V at 25 °C); IOUT 100 mA abs max; dropout 1.7 V typ; short-circuit limited, thermal shutdown | Ordering info p.1; Abs. Max. Ratings p.3; Elec. Char. 78L05 p.3 |
| 2 | GND | ground | - | 0 V (reference) | ground; center pin / tab on SOT-89 | Ordering info p.1 |
| 3 | IN | power_in | in | 30 V abs max | VIN 30 V abs max for VOUT 5-9 V; 7 V min for regulation; PD 350 mW (SOT-89); IQ 5.5 mA max | Ordering info p.1; Abs. Max. Ratings p.3; Elec. Char. 78L05 p.3 |
