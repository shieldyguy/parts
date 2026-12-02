# 0451005.MRL — Littelfuse 451 series Nano2 very fast-acting chip fuse, 5 A, 125 V, 2410

- datasheet: none filed — Littelfuse 451/453 Series Nano2 Fuse datasheet, Rev. unknown (Littelfuse
  serves it, assetguid 533cd5cc-956c-4243-867f-6ab5a62f6ba1, only to a browser; the LCSC and
  Mouser mirrors answered with HTML too on 2026-09-19). The figures below are DigiKey's and JLC's
  parametric rows for this part, which both quote the datasheet; the derating curve and the
  opening-time table are in the datasheet alone and are not here.
- package: 2410 (6.1 x 2.69 x 2.69 mm), square end blocks; the filed footprint is FUSE-SMD_L6.1-W2.6
- supply pin: none
- extracted: 2026-09-19

Drafted by Claude from distributor data, 2026-09-19; not yet checked against the datasheet.

A fuse has no polarity; the two pins are the same terminal seen from each end. What it
promises is the current it carries and the current it can interrupt; what it costs is a
drop the datasheet gives as cold resistance (not filed here).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | F | passive | - | 125 V max (AC or DC); 5 A rating; 50 A interrupting at 125 V | very fast acting (Nano2 wire-in-air); melting I2t 5.566 A2s; operating -55 to 125 C; UL, CSA, PSE approved. A chip fuse carries 100 % of its rating only at 25 C; Littelfuse's general guidance is 75 % of rating for continuous service, less when hot, so 5 A carries about 3 A hot. Above 50 A the fuse is not rated to clear the fault: something upstream must | DigiKey F2587TR-ND parameters; JLC C48467 row |

Not filed with this part: the temperature re-rating curve, the opening-time table (percent
of rating against time), cold resistance and voltage drop. Fetch the datasheet by hand and
add them before a board leans on any of the four.
