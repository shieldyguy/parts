# GT-TC048D-H025-L1 — G-Switch 4.2 x 3.2 mm SMD tact switch, SPST, 4 N, H 2.5 mm

- datasheet: datasheet.pdf — G-Switch GT-TC048X-HXXX-LX drawing, 2019-05-29, 1 p. (LCSC's copy, C843674); re-read 2026-12-03: rating 50 mA 24 V DC, -30 to 85 C, circuit diagram joins 1-2 and 3-4
- package: SMD-4P 4.2 x 3.2 mm, LCSC C843674
- supply pin: none
- extracted: 2026-09-25

Drafted by Claude from the JLC symbol and part listing, 2026-09-25.

The filed symbol draws a bar joining pins 1 and 2 and another joining 3 and 4,
with the contact between the bars: 1-2 is one node, 3-4 the other, and pressing
joins them. Same bonding and numbering as TS-1187A-B-A-B, so it drops into that
switch's nets unchanged; wire 1 to 3 (or any pin of one pair to one of the other).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | 1, 2 | passive | - | 24 V | one node, bonded inside; 50 mA, 100k cycles (L1), 400 gf (D) | datasheet; JLC symbol |
| 3,4 | 3, 4 | passive | - | 24 V | the other node, bonded inside | datasheet; JLC symbol |
