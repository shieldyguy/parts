# TPS7B6933QDBVRQ1 — TI 3.3 V 150 mA automotive LDO, 40 V input, SOT-23-5 (DBV)

- datasheet: datasheet.pdf — TPS7B69xx-Q1, SLVSCJ7 (2014-2015)
- package: SOT-23-5 (DBV): 1 IN, 2 NC, 3 GND, 4 GND, 5 OUT (Pin Functions p.3); part.json (LCSC C781801) agrees.
- supply pin: IN
- extracted: 2026-10-06

Drafted by Claude from the datasheet, 2026-10-06; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | IN | power | in | -0.3 to 45 V abs max; 45 V for 200 ms | operating 4 to 40 V at 1 mA (3.3 V version); UVLO on 3.65 V, off 3 V; IQ 15 uA typ, 25 uA max; input cap above 0.1 uF, rated above the input | Abs Max p.4 notes 3-4; Elec Char p.5; 9.2.2.1 |
| 2 | NC | - | - | - | no internal connection | p.3 |
| 3 | GND | ground | - | - | | p.3 |
| 4 | GND | ground | - | - | | p.3 |
| 5 | OUT | power | out | -0.3 to 7 V abs max | 3.3 V +-3% for VI 5 to 40 V, 1 to 150 mA; dropout 800 mV max at 100 mA; current limit 150 to 500 mA; CO 2.2 to 100 uF effective, ESR 1 mOhm to 2 Ohm | Abs Max p.4; Rec Op p.4; Elec Char p.5 |

Junction -40 to 150 C. RthJA 210 C/W in DBV (p.4).
