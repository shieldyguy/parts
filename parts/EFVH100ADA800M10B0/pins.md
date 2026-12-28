# EFVH100ADA800M10B0 — 80 uF 20 % 100 V aluminium electrolytic, SMD 10 x 10.5 mm, 105 C 2000 h (Follon FVH)

- datasheet: datasheet.pdf — Follon Electronics FVH Series (Standard) chip-type aluminium electrolytic capacitors, catalogue pages 25 to 27 and 11 (PDF pages 1 to 4; the pages are images)
- package: SMD can, 10 mm diameter x 10.5 mm; filed footprint CAP-SMD_BD10.0-L10.3-W10.3-FD
- supply pin: none (passive, polarised)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against PDF p.1 (specifications,
dimensions), p.2 and p.3 (ratings and ripple tables, frequency coefficients) and p.4 (part
number code). Page numbers here are the PDF's. C22387789.

Part code (p.4): FVH series, 100 = 100 V, A = no dummy terminal, DA = 380 mm paper reel,
800 = 80 uF, M = +-20 %, 10 = 10 mm diameter, B0 = 10.5 mm tall. The ratings tables (p.2, p.3)
have no 80 uF row at 100 V: the 100 V column lists 47 uF in 10 x 10.5 (140 mA rms), 47 uF in
10 x 13.5 (160 mA), 68 uF in 10 x 13.5 (180 mA) and larger cans, so this part's ripple current
is not stated. Those figures are at 105 C and 120 Hz; the frequency coefficient for cans of 4 to
10 mm is 1.50 at 10 kHz and above for 0.1 to 68 uF and 1.30 for 100 to 3300 uF (p.3). No ESR or
impedance figure at any frequency is given; tan delta is the only loss figure.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 0 to 100 V | positive terminal; 80 uF +-20 % at 120 Hz, 20 C; tan delta 0.14 max at 120 Hz, 20 C (100 V, 4 to 10 mm cans); leakage 0.01 CV or 3 uA, whichever is greater, after 2 min at rated voltage; -55 to 105 C; load life 2000 h at 105 C and rated voltage | p.1; p.4 |
| 2 | 2 | passive | - | - | negative terminal; no reverse voltage figure is given | p.1 |
