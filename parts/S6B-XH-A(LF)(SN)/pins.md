# S6B-XH-A(LF)(SN) — JST XH shrouded header, 6 circuits, 2.5 mm, side entry, through hole

- datasheet: datasheet.pdf — JST XH connector catalog, 5 pages (JLC's copy)
- package: through hole, 6 posts in one row at 2.5 mm
- supply pin: none
- extracted: 2026-12-17

Six separate posts; post n is pin n. Mates with the XHP-6 housing and SXH-001T-P0.6 contacts
(AWG 30 to 22).

Body, from the catalog (p.3, side entry type, 6 circuits): A (first to last post) 12.5 mm,
B (body along the row) 17.4 mm, 11.5 mm front to back, (6.1) mm above the board, tails 3.4 mm
below it. The mating face is 9.2 mm in front of the post row and the body's back 2.3 mm behind it.
With the XHP housing plugged in the assembly is 14.3 mm front to back (p.1). Board layout (p.1):
holes 0.9 +0.1/-0 mm at 2.5 ±0.05 mm, board 1.6 mm thick.

The footprint is JLC's. Origin on the post row's centre; post 1 at x = +6.25, post 6 at x = -6.25;
the mating face at y = -9.2 (KiCad's frame, y down). Its holes are 1.0 mm, the top of the
catalog's 0.9 +0.1. The 3D model is JLC's, 17.4 x 11.5 x 6.1 mm, seated with its underside on the
board (the automatic seat had sunk it 0.1 mm; set to 0 by `parts model`).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1, 2, 3, 4, 5, 6 | 1 to 6 | passive | - | 250 V AC, DC rated | post n is pin n; rated current 3 A AC, DC per contact with AWG 22 wire | p.1 |

Contact resistance 10 mΩ max initial, 20 mΩ after environmental tests; insulation resistance
1000 MΩ min; withstanding voltage 1000 V AC for one minute. Temperature range -25 to +85 C,
including the rise from the current. Post brass, tin over copper; wafer PA 66, UL94V-0, white.
