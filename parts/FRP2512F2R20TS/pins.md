# FRP2512F2R20TS — 2.2 ohm 1 % 2 W thick-film chip resistor, 2512 (FOJAN FRP high power)

- datasheet: datasheet.pdf — FOJAN (Fosan) FRP-Series High Power Thick Film Chip Resistor Product Specifications, FJ-JS-3001-V1.0, 2025.01.01 (LCSC host copy)
- package: 2512 (6432), 6.35 x 3.10 x 0.55 mm (p.3); filed footprint R2512
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against p.2 (part code), p.4
(electrical characteristics) and p.5 (derating curve, TCR table).

JLC attaches the FPL low-ohmic sheet (0.01 to 1 ohm) to this part number; 2.2 ohm is outside
that series. The FRP sheet is the one in this folder. Part code (p.2): RP = high power, 2512,
F = +-1 %, 2R20 = 2.2 ohm, T = 7 inch reel, S = Sn.

Rated voltage is the square root of P x R (p.4): 2.10 V and 0.95 A continuous for 2.2 ohm at
2 W. The 200 V figure is the series ceiling, not what this value may carry. Full power to 70 C
ambient, then a straight line to zero at 155 C (p.5): 94 % at 75 C, 71 % at 95 C. Pulse rating:
none beyond the short-time overload test, 5 times rated power for 5 s (p.6).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 200 V max working | 2.2 ohm +-1 %; 2 W at 70 C; +-400 ppm/C (1 ohm to under 10 ohm); max overload voltage 400 V; dielectric withstanding 500 V; -55 to 155 C; thick film (RuO2) | p.2; p.4; p.5 |
| 2 | 2 | passive | - | 200 V max working | the other terminal | p.4 |
