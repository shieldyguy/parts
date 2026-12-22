# TVS2200DRVR — TI 22 V unidirectional surge protection diode, flat clamp, WSON-6 (DRV, 2 x 2 mm)

- datasheet: datasheet.pdf — Texas Instruments TVS2200, SLVSED5A (December 2017, revised March 2018)
- package: WSON-6-EP (DRV), exposed thermal pad
- supply pin: none
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21. Pin numbers and names match the filed symbol and footprint (pads 1-6 counter-clockwise from pad 1, exposed pad 7). One channel: pins 4, 5 and 6 are the same protected node, pins 1, 2, 3 and the exposed pad are ground.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 4 | IN | passive | - | -0.5 to 22 V working | protected line; VRWM 22 V; VBR 24.6 V min, 25.9 typ, 27.6 max at 1 mA; VCLAMP 28 V max at 40 A 8/20 us (27.7 V max at 24 A); IPP 40 A, 1120 W 8/20 us; 5 A / 145 W 10/1000 us; IBR DC 18 mA max; ILEAK 62 nA max at 27 C; CIN 105 pF typ; IEC 61000-4-2 17 kV contact, 30 kV air | Pin Functions p.4; Abs Max p.5; ESD p.5; Electrical Characteristics p.6 |
| 5 | IN | passive | - | as pin 4 | same node as pin 4 | Pin Functions p.4 |
| 6 | IN | passive | - | as pin 4 | same node as pin 4 | Pin Functions p.4 |
| 1 | GND | passive | - | - | ground; forward (GND to IN) DC 500 mA max, VF 0.65 V max at 1 mA; forward surge 50 A 8/20 us | Pin Functions p.4; Abs Max p.5; p.6 |
| 2 | GND | passive | - | - | ground | Pin Functions p.4 |
| 3 | GND | passive | - | - | ground | Pin Functions p.4 |
| 7 | GND | passive | - | - | exposed thermal pad, ground | Pin Functions p.4 |

Operating ambient -40 to 125 C (Abs Max p.5).
