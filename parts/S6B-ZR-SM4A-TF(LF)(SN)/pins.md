# S6B-ZR-SM4A-TF(LF)(SN) — JST ZH shrouded header, 6 circuits, 1.5 mm, side entry, surface mount with solder tabs

- datasheet: datasheet.pdf — JST ZH connector catalog, 3 pages
- package: surface mount, 6 tails in one row at 1.5 mm, two solder tabs
- supply pin: none
- extracted: 2026-12-17

Six separate posts; pad n is house pin n. Pad 0, twice, is the two solder tabs.
Mates with the ZHR-6 housing and SZH-002T-P0.5 (AWG 28 to 26) or SZH-003T-P0.5 (AWG 32 to 28)
contacts (p.2).

Pad numbering is JLC's, as the footprint was filed 2026-09-12 (C265070): pad 1 at x = +3.75 and
pad 6 at x = -3.75, tails at y = -1.89 and tabs at y = +1.89 (KiCad's frame, y down); the F.Fab
pin 1 circle is at (6, -2.64). Every board drawn with this part carries that numbering: dock J5,
dock-quarter J5, dock-mini J5 (fabbed, JLC cart Y465), dsp-g474 CN2 (fabbed, Y468), dock-h503 J5,
rdco CN2, dock-battery J8, dock-mini-battery J6, waavtek-display J1. dock-mini and dsp-g474 are
built and work together through a ZH cable.

JST's ZH sheet p.3 (SM4 type, side entry type: seen into the mouth with the board below) draws
Circuit No.1 at the left, and KiCad's stock footprint
JST_ZH_S6B-ZR-SM4A-TF_1x06-1MP_P1.50mm_Horizontal has pad 1 at x = -3.75: the other end from the
house pad 1. By those two, house pad n is JST's circuit 7 - n. The plug on the dock-mini's cable carries
no circuit 1 mark. On 2026-12-17 the pads were renumbered to KiCad's (0beae393) and put back the same
day, so that the library and the boards drawn with it number the row one way. A cable between two
boards is checked by net against the post's place in the row, not by pin number.

`kicad/GS.pretty/CONN-SMD_S6B-ZR-SM4A-TF.kicad_mod`, the old package footprint, carries the same
numbering: old stage boards and a tools test fixture name it.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1, 2, 3, 4, 5, 6 | 1 to 6 | passive | - | 50 V AC, DC rated | pad n is house pin n; rated current 1.0 A AC, DC per contact with AWG 26 wire | p.1 |
| 0 | 0 | passive | - | - | the two solder tabs; no circuit | p.3 |

Contact resistance 20 mΩ max initial, 30 mΩ after environmental tests; insulation resistance
500 MΩ min; withstanding voltage 500 V AC for one minute. Temperature range -25 to +85 C,
including the rise from the current. Board 0.6 to 1.2 mm or 1.6 mm thick (p.1). Pin brass, tin
over copper; wafer PA 6T, UL94V-0, natural (ivory); solder tab brass, tin over copper (p.3).
