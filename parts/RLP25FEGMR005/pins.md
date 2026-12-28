# RLP25FEGMR005 — 5 mohm 1 % 3 W metal-alloy current shunt, 2512 (TA-I RLP)

- datasheet: datasheet.pdf — TA-I Technology, High Power Current Sensing Resistors RLP Series, TRLP-250S008F, 2016/10/11 (JLC's copy, C393074)
- package: 2512 (6432), 6.4 x 3.2 x 0.7 mm, terminal 0.9 mm for values over 4 mohm (p.1); filed footprint RES-SMD_L6.4-W3.2-1
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against p.1 (part code, dimensions),
p.2 (features) and p.3 (derating curve, rated current, pads). Page numbers are the sheet's
printed ones.

Part code (p.1): RLP, 25 = 2512, F = +-1 %, E = embossed tape, G = 3 W, R005 = 5 mohm. Metal
alloy plate under a polymer coat (p.1). Rated current is the square root of P/R (p.3): 24.5 A,
0.122 V across the part. The 2 W and 3 W ratings need 300 mm2 of solder pad and trace in all
(p.2). Full power to 70 C ambient, then a straight line to zero at 170 C (p.3). No
working-voltage and no inductance figure is given. Pulse rating: none beyond the short-time
overload test, 5 times rated power for 5 s (p.2).

The maker's pads for values over 4 mohm are 2.1 x 4.0 mm with a 4.1 mm gap, with the sensing
traces taken from the inner edges (p.3); the filed footprint is 2.5 x 3.4 mm pads with a 3.7 mm
gap. Two terminals: Kelvin taps are the board's to make.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | - | 5 mohm +-1 %; 3 W at 70 C on 300 mm2 of copper; +-50 ppm/C; -55 to 170 C; insulation 100 Mohm minimum; AEC-Q200 tests | p.1; p.2 |
| 2 | 2 | passive | - | - | the other terminal | p.2 |
