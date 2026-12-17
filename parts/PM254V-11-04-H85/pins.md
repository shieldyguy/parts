# PM254V-11-04-H85 — XFCN 2.54 mm single-row socket strip, 4 positions, straight, 8.5 mm tall

- datasheet: datasheet.pdf — XFCN drawing PM254V-11-XX-H85, rev A1, 2024.05.24, one page (JLC's copy)
- package: through hole, 4 contacts in one row at 2.54 mm
- supply pin: none
- extracted: 2026-12-17

Four separate contacts; contact n is pin n. Each takes a 0.64 mm square header pin from the top
(the drawing names XFCN's PZ254 single-row header as the mate).

Body, from the drawing: 8.50 mm tall and 2.50 mm wide (the title block's tolerance for two
decimals is ±0.15), 2.54 x 4 + 0.5 = 10.66 ±0.40 mm long. Tail 0.64 x 0.40 ±0.05 mm, 3.20 ±0.20 mm
below the body. Recommended hole 1.02 mm.

The footprint is JLC's. Its four holes are at 2.54 mm in one row, as the drawing has them. Its
holes are 1.1 mm where the drawing recommends 1.02 mm. The 3D model is JLC's: body 10.66 x 2.50,
0 to 8.5 mm above the board, tails 3.0 mm below it.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1, 2, 3, 4 | 1 to 4 | passive | - | - | contact n is pin n; rated current 3 A per contact; no rated voltage is given, only a 600 V AC one-minute withstand test | p.1 |

Contact resistance 20 mΩ max; insulation resistance 1000 MΩ min. Operating temperature -40 to
105 C. Contact brass, matte tin or gold over nickel; insulator PA6T, UL94V-0, black.
