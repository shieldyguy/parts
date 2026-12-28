# DB128L-5.08-2P-GN-S — 2-way 5.08 mm screw terminal block, through-hole, green (Dorabo DB128L)

- datasheet: datasheet.pdf — Dorabo DB128L-5.08 drawing with its technical data table, one page, 2022.11.25
- package: through-hole, 2 positions at 5.08 mm; filed footprint CONN-TH_2P-P5.08_DB128L-5.08-2P
- supply pin: none (connector)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against the technical data table on
p.1. C395868.

Two rating sets on the drawing (p.1): UL, group B 300 V 16 A and group D 300 V 10 A, wire
22 to 12 AWG; IEC, 20 A with 250 V (overvoltage category III, pollution degree 3), 400 V (III, 2)
or 630 V (II, 2), impulse 4 kV, 2.5 mm2 wire. Withstand 1600 V for 1 minute. Screw M2.5,
0.4 N m. -40 to 105 C; no derating of current with temperature is given.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 300 V | UL group B 300 V 16 A, group D 300 V 10 A; IEC 20 A; wire 22 to 12 AWG, 2.5 mm2; -40 to 105 C | p.1 |
| 2 | 2 | passive | - | 300 V | as pin 1 | p.1 |
