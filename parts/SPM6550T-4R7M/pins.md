# SPM6550T-4R7M — 4.7 uH 20 % shielded metal-composite power inductor, 7.1 x 6.5 x 5.0 mm (TDK SPM6550)

- datasheet: datasheet.pdf — TDK Inductors for Power Circuits, SPM series, SPM6550 type, September 2016 (Chinese edition)
- package: 7.1 x 6.5 x 5.0 mm SMD; filed footprint IND-SMD_L7.1-W6.5
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against p.3 (temperature range) and
p.6 (electrical characteristics table and its notes). C138678.

Rated current is the smaller of Isat and Itemp (p.6): Isat 7.6 A typ is where inductance has
fallen 20 % from its initial value, Itemp 7.0 A typ is a 40 C rise from self-heating, so the
rating is 7.0 A. Both are typical figures; no maximum is given. Inductance is measured at
100 kHz. The operating range of -40 to 125 C includes the self-heating (p.3). No voltage rating,
core-loss or Q figure is tabulated.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | - | rated 7.0 A; 4.7 uH +-20 % at 100 kHz; DCR 23.7 mohm max, 21.5 mohm typ; Isat 7.6 A typ (20 % drop); Itemp 7.0 A typ (40 C rise); -40 to 125 C with self-heating | p.3; p.6 |
| 2 | 2 | passive | - | - | the other terminal; no polarity | p.6 |
