# 3403.0176.11 — Schurter UMT 250 surface mount fuse, 10 A, time-lag T, 250 V AC, 125 V DC, 3 x 10.1 mm

- datasheet: datasheet.pdf — Schurter UMT 250 data sheet (PG01_2), fetched 2026-12-01; one sheet for the whole series
- package: surface mount, 10.1 x 3 x 3 mm, two end caps
- supply pin: none
- extracted: 2026-12-02

A fuse has no polarity; the two pins are the same element seen from each end. The footprint is
JLC's (C3158655) and matches the datasheet's soldering pads on p.3: two pads 2 x 3.75 mm with
6.5 mm between them.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1, 2 | F | passive | - | 250 V AC or 125 V DC; 10 A rating; breaks 35 A at 250 V AC and at 125 V DC (UL), 200 A at 63 V AC or DC | time-lag T; melting I2t 170 A2s at 10 times rating (typical) | p.1, p.5 |

Pre-arcing time for the 8 A and 10 A ratings (p.3): at the rated current, not less than 4 hours;
at 2 times, 120 s at most; at 10 times, between 10 ms and 100 ms. Voltage drop at rated current:
73 mV typical, 220 mV maximum; power dissipation at 1.25 times rated current 3500 mW (p.5).
Admissible ambient temperature -55 to 125 C; the derating curve on p.3 gives the percentage of
rating against ambient temperature and is not copied here. Above the breaking capacity the
fuse is not rated to clear the fault. PSE approval states 100 A at 250 V AC (p.5, note 4).
