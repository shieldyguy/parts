# FRM121WFR030TM — 30 mohm 1 % 1 W metal-alloy current shunt, 1206 (FOJAN FRM)

- datasheet: datasheet.pdf — FOJAN (Fosan) FRM Series Low Resistance Alloy Resistor Product Specifications, FJ-JS-3001-V1.0, 2025.09.24 (LCSC's copy, C7467249, the family sheet; this part is C7467247)
- package: 1206, 3.2 x 1.6 x 0.7 mm (p.4); filed footprint R1206
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against p.2 (part code), p.4
(dimensions, pads), p.5 (electrical characteristics) and p.8 (derating curve). Page numbers are
the sheet's printed ones.

Part code (p.2): RM = metal, 12 = 1206, 1W, F = +-1 %, R030 = 30 mohm, T = 7 inch reel, M = metal.
Manganese-copper element (p.3). The 31 A rated and 70 A overload figures are the 1206 1 W row's,
for its lowest value. For 30 mohm at 1 W the current is the square root of P/R: 5.77 A, 0.173 V
across the part. Full power to 70 C ambient, then a straight line to zero at 170 C (p.8). No
working-voltage or inductance figure is given. Pulse rating: none beyond the short-time overload
test, 5 times rated power for 5 s (p.6).

The maker's pads for 1206 are 1.7 x 1.8 mm with a 1.6 mm gap (p.4); the filed footprint is the
house R1206 (1.2 x 1.7 mm pads, 1.75 mm gap). Two terminals: Kelvin taps are the board's to make.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | - | 30 mohm +-1 %; 1 W at 70 C; +-50 ppm/C; -55 to 170 C; dielectric withstanding 500 V DC; AEC-Q200 tests | p.2; p.5 |
| 2 | 2 | passive | - | - | the other terminal | p.5 |
