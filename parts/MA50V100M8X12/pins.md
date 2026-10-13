# MA50V100M8X12 — 100 uF 50 V solid polymer aluminum, SMD can 8 x 12

- datasheet: datasheet.pdf — Shenzhen JIERR (jieerrui), MA series, Rev 2.0 (LCSC copy)
- package: SMD can, D8 x L12 mm, land 8.3 x 8.3 mm (p.2 Dimensions, 8x12.5 row), 11.5 mm seated (JLC)
- supply pin: none (passive)
- extracted: 2026-10-13

Polarity: pad 1 is +. The datasheet draws the resin base with its chamfered corners on one side
(p.2) but does not label it; on SMD aluminum cans the chamfered side is the positive terminal, and
the filed footprint puts pad 1 there. Check the first reel's base marking.

Potting: the datasheet says nothing either way. Solid polymer, no liquid electrolyte (the hybrid
EEHZC1H470P's hydrogen problem), but a rubber end seal at the board side; prove it on a potted
coupon (thermal cycle, C and ESR before and after) before a potted production run.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | + | passive | - | 50 V max | 100 uF +/-20 % at 120 Hz; ESR 25 mohm max at 100 kHz; ripple 3.1 A at 100 kHz, 105 C; leakage <= 0.2CV or 500 uA after 2 min; 2000 h at 105 C (C within 20 %, ESR <= 150 %); 1000 h at 60 C 90-95 % RH; -55 to +105 C; no surge rating given | Specification p.1; Electrical characteristics p.4 (50 V, 100 uF row) |
| 2 | - | passive | - | - | negative terminal | p.2 |
