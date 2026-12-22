# HHV1210R7475K101NSVK — 4.7 uF 100 V X7R ceramic capacitor, 1210, 10 %

- datasheet: datasheet.pdf — Suining Hongming Huaci (Chinocera) HHV high-voltage series, version HC202002 (LCSC's copy, C33546021)
- package: 1210 (3225), 3.20 x 2.50 mm; thickness code V = 2.50 mm (p.2 table 6-1); filed footprint C1210
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21. Page numbers are the sheet's own ("第 N 页"),
one less than the PDF page.

The sheet is a series catalogue with no page for this part. Part code (p.1): 1210, R7 = X7R,
475 = 4.7 uF, K = +-10 %, 101 = 100 Vdc, N = Cu/Ni/Sn, S = embossed tape, V = 2.5 mm thick,
K = 7 inch reel. The range table (8-2, p.5) lists 4.7 uF at 100 V in 1210 with thickness P
(1.6 mm), not V: the 2.5 mm part is not in this edition's table.

DC bias: no figure for this part. The one curve (section 13 graph 3, p.19) is labelled only
"X7R", stops at 40 Vdc and is "for reference only": about -13 % at 9 V, -33 % at 18 V, -60 % at
36 V; 52 V is off the plot. ESR, ripple current and self-heating: not stated; the |Z| plot
(p.19) has no 4.7 uF curve.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 100 V rated | 4.7 uF +-10 % at 1 kHz, 1.0 Vrms, 25 C; X7R, +-15 % over -55 to 125 C against 20 C; tan delta 2.5 % max at 1 kHz; insulation Ri x C over 100 s (about 21 Mohm at 4.7 uF), 25 C, rated voltage, 60 s; withstands 200 % of rated for 5 s | p.1; section 5 p.2; 8-2 p.5; 9-1 items 3-4 p.6, item 5 p.7; 9-2 item 6 p.7 |
| 2 | 2 | passive | - | 100 V rated | the other terminal; not polarised | p.2 |
