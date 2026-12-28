# 0603WAF1212T5E — 12.1 kohm 1 % 0.1 W thick film chip resistor, 0603 (Uniroyal)

- datasheet: datasheet.pdf — Uniroyal Thick Film Chip Resistors Data Sheet, 01005 to 2512 series, V.3, Feb 12 2019 (the series sheet the house 0603WAF parts carry)
- package: 0603, 1.6 x 0.8 x 0.45 mm (p.4); filed footprint R0603
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against p.2 (part code), p.4
(dimensions, resistance range), p.5 (ratings, derating curve, voltage rating) and p.6
(temperature coefficient, short-time overload). C22864, a JLC extended part: JLC has no basic or
preferred 0603 1 % part at this value.

Part code (p.2): 0603, WA = 1/10 W, F = +-1 %, 1212 = 12.1 kohm, T5 = tape and reel of 5000,
E = lead free. The continuous working voltage is the smaller of 75 V and the square root of
P x R (p.5): 34.8 V for 12.1 kohm, where the part dissipates its whole 0.1 W. Full power to 70 C
ambient, then a straight line to zero at 155 C (Figure 1, p.5). Overload: 2.5 times that voltage
or 150 V, whichever is less, for 5 s (p.5, p.6). No pulse rating beyond it.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 34.8 V across the part | 12.1 kohm +-1 %; 0.1 W at 70 C; 75 V max working, 150 V max overload, 300 V dielectric withstanding; +-100 ppm/C above 10 ohm; -55 to 155 C | p.4; p.5; p.6 |
| 2 | 2 | passive | - | - | the other terminal | p.5 |
