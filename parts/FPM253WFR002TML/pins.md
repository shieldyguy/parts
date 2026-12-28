# FPM253WFR002TML — 2 mohm 1 % 3 W metal-alloy current shunt, 2512 large electrode (FOJAN FPM)

- datasheet: datasheet.pdf — FOJAN (Fosan) FPM Series Low Resistance High Power Alloy Resistor Product Specifications, FJ-JS-3001-V1.0, 2025.09.24 (LCSC's copy, C7420017)
- package: 2512 (6432), 6.4 x 3.2 x 0.9 mm, 2512-L electrode 2.1 mm (p.4); filed footprint RES-SMD_L6.4-W3.2_SD2512
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against p.2 (part code), p.3-4
(dimensions, pads, electrical characteristics) and p.7 (derating curve). Page numbers are the
sheet's printed ones.

Part code (p.2): PM = high power metal, 25 = 2512, 3W, F = +-1 %, R002 = 2 mohm, T = 7 inch reel,
M = metal, L = large electrode. Manganese-copper element (p.3). Two terminals: the Kelvin taps
are the board's to make, at the inner edges of the pads; the maker measures at the bottom, four
wire, on 5.6 mm spacing (p.5). Recommended pads for 2512-L are 3.1 x 4.0 mm with a 1.3 mm gap
(p.4), which the filed footprint matches.

The 54 A rated and 122 A overload figures are the 2512-L row's, for its lowest value. For 2 mohm
at 3 W the current is the square root of P/R: 38.7 A. Full power to 70 C ambient, then a straight
line to zero at 170 C (p.7). No working-voltage or inductance figure is given ("low inductance"
only, p.2). Pulse rating: none beyond the short-time overload test, 5 times rated power for 5 s (p.5).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | - | 2 mohm +-1 %; 3 W at 70 C; +-50 ppm/C; -55 to 170 C; dielectric withstanding 500 V DC; AEC-Q200 tests | p.2; p.4 |
| 2 | 2 | passive | - | - | the other terminal | p.4 |
