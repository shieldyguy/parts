# PM254-1-10-Z-8.5 — HCTL 2.54 mm single-row socket strip, 10 positions, straight, 8.5 mm tall

- datasheet: datasheet.pdf — HCTL drawing PM254-1-N-Z-8.5-XX (L11.7), rev A, one page (JLC's copy; LCSC's own address answered with a redirect page on 2026-12-11)
- package: through hole, 10 contacts in one row at 2.54 mm
- supply pin: none
- extracted: 2026-12-11

Ten separate contacts; contact n is pin n. Each takes a 0.64 mm square header pin from the top.

Body, from the drawing: 8.5 ±0.15 mm tall, 2.50 ±0.15 mm wide, 2.54 x 10 + 0.40 = 25.8 mm long.
Tail 0.64 x 0.40 mm, 3.2 ±0.25 mm below the body; 11.7 ±0.3 mm overall. Recommended hole 1.02 mm.

The footprint is JLC's. Its ten holes are at 2.54 mm in one row, as the drawing has them. Its
holes are 1.1 mm where the drawing recommends 1.02 mm.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 | 1 to 10 | passive | - | - | contact n is pin n; rated current 3.0 A per contact; no rated voltage is given, only a 1000 V AC/DC withstand test | p.1 |

Contact resistance 20 mΩ max; insulation resistance 1000 MΩ min. Operating temperature -40 to
105 C; soldering 260 ±5 C for 5 s. Contact copper alloy, gold or tin over nickel; insulator
PA6T, UL94V-0.
