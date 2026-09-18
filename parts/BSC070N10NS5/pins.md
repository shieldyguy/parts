# BSC070N10NS5 — Infineon OptiMOS 5 100 V N-channel MOSFET, 7 mOhm, PG-TDSON-8

- datasheet: datasheet.pdf — Infineon BSC070N10NS5, Rev.2.3, 2019-11-13 (LCSC copy)
- package: PG-TDSON-8 (SuperSO8, 5 x 6 mm), drain on the exposed pad
- supply pin: none
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Pin 9 is the exposed drain pad; the filed symbol carries it, so a board's drain copper has a
net.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 4 | G | analog_in | in | ±20 V abs max | VGS(th) 2.2/3.0/3.8 V at ID 50 uA; IGSS 10/100 nA at 20 V; Ciss 2100/2700 pF; Qg 30/38 nC, Qgs 10 nC, Qgd 6/10 nC; RG 1.0/1.5 Ohm | Table 2 p.3; Tables 4-6 p.4 |
| 1,2,3 | S | passive | - | - | source; body diode VSD 0.9/1.1 V at IF 40 A; IS 76 A, 320 A pulsed | Table 7 p.5 |
| 5-9 | D | passive | - | 100 V abs max drain to source | ID 80 A (TC 25 C), 14 A at TA 25 C on 6 cm2; RDS(on) 6.0/7.0 mOhm at VGS 10 V, 40 A, 7.6/10.2 mOhm at 6 V; IDSS 0.1/1 uA at 100 V (25 C); V(BR)DSS 100 V min; EAS 73 mJ; RthJC 0.9/1.5 K/W, RthJA 50 K/W on 6 cm2 | Tables 2-3 p.3; Table 4 p.4 |

Junction -55 to 150 C (Table 2 p.3).
