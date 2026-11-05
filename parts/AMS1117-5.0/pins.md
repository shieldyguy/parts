# AMS1117-5.0 — AMS 5.0 V 1 A low-dropout regulator, SOT-223

- datasheet: datasheet.pdf — Advanced Monolithic Systems 1 A LDO data sheet; no document number, revision or date printed
- package: SOT-223 (3 pin fixed version, tab is output)
- supply pin: 3 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | GND | ground | - | 0 V (reference) | ground (adjust pin on the adjustable version) | Pin connections p.1 |
| 2 | VOUT | power_out | out | 4.85 to 5.15 | 5.000 V typ (4.925-5.075 V at 25 °C, VIN 6.5 V); current limit 0.9-1.5 A; dropout 1.3 V max at 0.8 A; needs 10 mA minimum load | Pin connections p.1; Elec. Char. p.2-3 |
| 3 | VIN | power_in | in | 15 V abs max | input; power dissipation internally limited; theta-JA 90 °C/W (SOT-223) | Pin connections p.1; Abs. Max. Ratings p.2 |
| 4 | VOUT | power_out | out | 4.85 to 5.15 | the SOT-223 tab, tied to VOUT (pin 2) | Pin connections p.1 ("TAB IS OUTPUT") |
