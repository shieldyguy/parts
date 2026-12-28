# XEL4030-471MEC — Coilcraft shielded composite power inductor, 0.47 uH 20 %, 4.6 mohm, Isat 15.5 A

- datasheet: datasheet.pdf — Coilcraft Document 1321, Shielded Power Inductors XEL4030, revised 02/19/26
- package: SMD 4 x 4 mm, XEL4030; filed footprint IND-SMD_L4.0-W4.0_B
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against p.1 (table and notes) and the
0.47 uH L vs Current plot on p.2.

Isat in the table is the DC current at 25 C for a 30 % drop (typical, note 5). The 10 % and 20 %
points are not tabulated; the p.2 plot reads about 8 A for 10 % down and about 12 A for 20 %
down, and about 0.45 uH at 6 A. Irms is the current for the stated rise from 25 C ambient,
reference only (note 6). Made for 2 to 5 MHz switching (p.1), but no AC loss figure is printed.
The dimension drawing is not in this three-page sheet.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 80 V operating | 0.47 uH +-20 % at 1 MHz, 0.1 Vrms, 0 A; DCR 4.10 mohm typ, 4.60 mohm max; SRF 95 MHz typ; Isat 15.5 A (30 % drop, typ); Irms 12.3 A for a 20 C rise, 15.6 A for 40 C; ambient -40 to 125 C with the 40 C Irms, part 165 C max; AEC-Q200 | p.1 |
| 2 | 2 | passive | - | 80 V operating | the other end; not polarised | p.1 |
