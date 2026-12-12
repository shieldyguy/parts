# SMTSOM230BTR — YIYUAN M2 x 3.0 mm SMT round standoff (PCB SMD nut connector), brass, threaded through

- datasheet: datasheet.pdf — YIYUAN "PCB SMD nut connector" series sheet (LCSC copy, C5221851), 3 pages
- package: round brass standoff soldered on its base, a short pilot into a hole in the board. Table p.2,
  the M2x0.4 row, length code 3 (in the through-thread lengths; blind holes are listed apart).
- supply pin: none
- extracted: 2026-12-11

Drafted by Claude from the datasheet, 2026-12-11.

From the table p.2 (M2x0.4 row), mm:
- H, height above the board: 3.0 ±0.13 (the length code).
- R, body diameter: 5.56 ±0.13 (round; the hex A/L columns are blank for M2).
- C, pilot diameter: 3.6 max; A, pilot length: 1.53 max; minimum sheet thickness 1.53, so the pilot does
  not pass a 1.6 mm board.
- thread: M2x0.4, through.
- hole in the board: 3.73 +0.08; minimum solder pad diameter 6.2.
- rated current 30 A; tightening torque 1.5 kgf·cm.

Footprint as filed (centred): one SMD pad 1, ø6.2, over a plated hole pad 1, drill ø3.75, land ø4.0. EasyEDA's
footprint had a ø6.0 pad and a ø4.2 hole (the M2.5/M3 rows' 4.22); both were set to the M2 row by hand
(part.json _filed.land). Silk ring ø6.6.

The 3D model is built123d from the same row (EasyEDA's STEP had a ø4.09 x 2.5 pilot and a ø3.15 bore, the
M2.5/M3 geometry): body ø5.56 x 3.0 above the board with a 0.2 chamfer, pilot ø3.6 x 1.53 below, ø1.6 bore
(the M2 minor diameter) through. Measured from the STEP: extent ±2.78 in X and Y, Z -1.53 to 3.00.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | - | the standoff body; 30 A rated; usually tied to ground or a chassis net | p.2 |
