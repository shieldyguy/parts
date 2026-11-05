# HT7533-1 — Holtek 3.3 V 100 mA TinyPower LDO, 30 V input, SOT-89

- datasheet: datasheet.pdf — Holtek HT75xx-1, Rev 2.80, April 10, 2024
- package: SOT-89 (3-pin)
- supply pin: 2 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | GND | ground | - | 0 V (reference) | ground | Pin Assignment p.4; Pin Descriptions p.5 |
| 2 | Vin | power_in | in | -0.3 to 33 | supply abs max -0.3 to 33 V; 30 V max operating; ISS 4.0 uA max; PD 0.50 W (SOT89), theta-JA 200 °C/W | Abs. Max. Ratings p.4; Thermal Information p.4; Elec. Char. HT7533-1 p.7 |
| 3 | Vout | power_out | out | 3.201 to 3.399 | 3.300 V typ at VIN 5.3 V, 10 mA; IOUT 70 mA min / 100 mA typ; dropout 55 mV max at 1 mA | Pin Descriptions p.5; Elec. Char. HT7533-1 p.7 |
