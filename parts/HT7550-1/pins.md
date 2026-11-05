# HT7550-1 — Holtek 5.0 V 100 mA low-quiescent LDO, 30 V input, SOT89

- datasheet: datasheet.pdf — Holtek HT75xx-1, Rev 2.40, August 07, 2018
- package: SOT89 (1 GND, 2 VIN, 3 VOUT)
- supply pin: 2 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | GND | ground | - | 0 V | ground; ISS 4.0 uA max no load | Pin Assignment p.2; Pin Descriptions p.3 |
| 2 | Vin | power_in | in | -0.3 to 33 V | supply abs max; 30 V max operating input; PD 0.50 W (SOT89, 25 C), theta-JA 200 C/W | Pin Assignment p.2; Abs. Max. Ratings p.2; Thermal Information p.2; HT7550-1 Electrical Characteristics p.7 |
| 3 | Vout | power_out | out | 4.85 to 5.15 V | 5.000 V typ at VIN 7 V, 10 mA; IOUT 100 mA min (150 typ) at VIN 7 V; dropout 55 mV max at 1 mA | Pin Assignment p.2; HT7550-1 Electrical Characteristics p.7 |
