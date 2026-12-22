# 2929SQ-501GEC — Coilcraft square air-core inductor, 500 nH 2 %, 16.5 mohm, Irms 4.3 A

- datasheet: datasheet.pdf — Coilcraft Document 720, Square Air Core Inductors 1515SQ, 2222SQ, 2929SQ, revised 12/01/21
- package: SMD 14.00 x 7.49 x 7.24 mm (p.2, 2929SQ-501 row); filed footprint IND-SMD_2929SQ-501GEC
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against p.1 (table and notes), p.2
(dimensions, land pattern) and p.3 (Q and L against frequency).

Suffix G is 2 %, E is tin-silver over copper, C is the 7 inch reel (p.1 note 1). Air core, so no
saturation current is given and none applies. Irms is "Current that causes a 20°C temperature
rise from 25°C ambient", for reference only (note 6): a DC heating figure. Q is tabulated only at
50 MHz; the typical curve on p.3 starts at 1 MHz, where the 500 nH part reads about 28, and reads
about 40 at 2.4 MHz and 80 at 10 MHz. No Q or AC resistance is given below 1 MHz. Land pattern:
two lands 2.29 x 8.26 mm on 13.21 mm centres, which the filed footprint matches.

No 3D model: EasyEDA has none for this part and none is filed.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | - | 500 nH +-2 % at 50 MHz, 0.1 Vrms, 0 A; DCR 16.5 mohm max; Irms 4.3 A for a 20 C rise; Q 180 typ at 50 MHz; SRF 0.500 GHz min; ambient -40 to 125 C with Irms, part 145 C max; TCL +5 to +70 ppm/C. No voltage rating given | p.1 |
| 2 | 2 | passive | - | - | the other end; not polarised | p.2 |
