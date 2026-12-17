# S6B-ZR-SM4A-TF(LF)(SN) — JST ZH shrouded header, 6 circuits, 1.5 mm, side entry, surface mount with solder tabs

- datasheet: datasheet.pdf — JST ZH connector catalog, 3 pages
- package: surface mount, 6 tails in one row at 1.5 mm, two solder tabs
- supply pin: none
- extracted: 2026-12-17

Six separate posts; post n is pin n, JST's Circuit No. n. Pad 0, twice, is the two solder tabs.
Mates with the ZHR-6 housing and SZH-002T-P0.5 (AWG 28 to 26) or SZH-003T-P0.5 (AWG 32 to 28)
contacts (p.2).

Pad numbering corrected 2026-12-17 against JST's ZH sheet p.3 (SM4 type, side entry type: seen
into the mouth with the board below, Circuit No.1 is at the left) and KiCad's stock footprint
JST_ZH_S6B-ZR-SM4A-TF_1x06-1MP_P1.50mm_Horizontal (pad 1 at x = -3.75). JLC's footprint, as filed
2026-09-12, had the row mirrored: pad 1 at x = +3.75. Now pad 1 is at x = -3.75 and pad 6 at
x = +3.75, tails at y = -1.89 and tabs at y = +1.89 (KiCad's frame, y down), the same way round as
KiCad's; the F.Fab pin 1 circle is at (-6, -2.64). No pad moved; the symbol and the 3D model are
as they were. Made with `parts pad --renumber`, recorded in part.json `pad_edits`.

Boards drawn before 2026-12-17 carry the mirrored numbering: dock J5, dock-quarter J5, dock-mini
J5 (fabbed, JLC cart Y465), dsp-g474 CN2 (fabbed, Y468), dock-h503 J5, rdco CN2, dock-battery J8,
dock-mini-battery J6, waavtek-display J1. dock-mini and dsp-g474 carry the same mirror with the
same pin table, so a 1:1 ZH cable joins like nets between them. A board holds the footprint it
was drawn with until `pcb update SHEET.kicad_sch --swap` is run on it.

`kicad/GS.pretty/CONN-SMD_S6B-ZR-SM4A-TF.kicad_mod`, the old package footprint, is left as it was, mirrored numbering included: old stage boards and a tools test fixture name it.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1, 2, 3, 4, 5, 6 | 1 to 6 | passive | - | 50 V AC, DC rated | post n is pin n; rated current 1.0 A AC, DC per contact with AWG 26 wire | p.1 |
| 0 | 0 | passive | - | - | the two solder tabs; no circuit | p.3 |

Contact resistance 20 mΩ max initial, 30 mΩ after environmental tests; insulation resistance
500 MΩ min; withstanding voltage 500 V AC for one minute. Temperature range -25 to +85 C,
including the rise from the current. Board 0.6 to 1.2 mm or 1.6 mm thick (p.1). Pin brass, tin
over copper; wafer PA 6T, UL94V-0, natural (ivory); solder tab brass, tin over copper (p.3).
