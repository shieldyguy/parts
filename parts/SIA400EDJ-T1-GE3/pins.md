# SiA400EDJ-T1-GE3 — N-Channel 30 V (D-S) MOSFET, PowerPAK SC70-6L-Single

- datasheet: datasheet.pdf — Vishay Siliconix DN67844 (Document Number 67844), Rev. B / S13-0787, 15-Apr-13
- package: PowerPAK SC70-6L-Single, 2.05 mm x 2.05 mm — SINGLE N-channel MOSFET (the "-Single" suffix
  and the Product Summary's one VDS/RDS(on)/Qg row confirm this is one die, not a dual). Package
  Information doc (Doc #73001) distinguishes "Single Pad" vs "Dual Pad" variants of this same
  outline; the Single Pad backside view (p.7) is the one that applies here.
- gate pin: 3 (G)
- RDS(on): 0.016 - 0.019 Ω (typ 0.019 Ω) at VGS >= 4.5 V, ID = 11 A;
           0.019 - 0.025 Ω (typ 0.025 Ω) at VGS >= 2.5 V, ID = 9.6 A — needed for charge-pump
           time-constant work elsewhere. §Specifications table p.2 (also Product Summary p.1).
- extracted: 2026-08-04

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 3 | G | logic_in | in | ± 12 V (VGS abs max) | gate | §Absolute Maximum Ratings p.1 |
| 1,2,5,6 | D | passive | - | 30 V VDS abs max | drain — 4 leads tied to one internal drain pad (PowerPAK single-pad die-attach); pin 1 pairs with 6, pin 2 with 5, per Pin Configuration diagram p.1 read against Package Info backside view p.7 | §Absolute Maximum Ratings p.1; Pin Configuration diagram p.1; Package Information (Doc #73001) backside view p.7 |
| 4 | S | passive | - | - | source, single lead | Pin Configuration diagram p.1 |
| 7 | S (source strip) | passive | - | - | small backside strip pad (D2 0.235 x E2 0.395 mm nom.) between leads 3 and 4, joined to lead 4: source. Datasheet shows it as the pad marked S on the p.1 package drawing; pin number 7 is the footprint's EDA numbering, not a Vishay lead number | Package drawing p.1 (pad marked S); Package Information backside view of single p.7 (D2, E2) |
| 8 | D (exposed pad) | passive | - | 30 V VDS abs max | large backside die-attach / thermal pad (D1 0.95 x E1 1.50 mm nom.), joined to leads 1, 2, 5, 6: drain. Pin number 8 is the footprint's EDA numbering; Vishay numbers only the 6 leads | Package drawing p.1 (pad marked D); Package Information backside view of single p.7 (D1, E1) |

Note: VDS abs max is 30 V. On a 24 V rail that is only 6 V of headroom — worth a second look
wherever this part sees switching transients, but that judgment belongs to the board review, not
this cache entry.
