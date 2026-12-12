# UJ2W-MIBH-4-SMT-TR — Same Sky (formerly CUI Devices) USB 2.0 micro B receptacle, waterproof IP67, flanged, right angle, SMT

- datasheet: datasheet.pdf — Same Sky UJ2W-MIBH-4-SMT-TR, rev 1.06, 09/12/2024 (sameskydevices.com/product/resource/uj2w-mibh-4-smt.pdf)
- package: five SMT contacts at 0.65 pitch, two plated shell stakes in slots, two unplated locating pegs, and a
  17.0 mm flange with two ø1.60 holes 14.0 apart for screws into the enclosure wall. Mechanical drawing and
  Recommended PCB Layout, p.2. Silicone O-ring OR-10 on the sleeve (p.2; seal against the chassis p.3).
- supply pin: none
- distributor: not carried by JLC/LCSC. DigiKey 102-4009-1-ND (active, 4,931 in stock 2026-12-11, $2.53 at 100).
- extracted: 2026-12-11

Drafted by Claude from the datasheet, 2026-12-11.

Footprint as filed (mm, footprint frame, Y down; origin on the mouth's axis at the PCB edge, filed as the panel
feature `plug`; the mouth points +Y, down the screen in KiCad; pin 1 at -X), all from the Recommended PCB Layout p.2:
- PCB edge (Dwgs.User line) at Y 0: the flange's front face sits on it, where the enclosure wall goes.
- pads 1..5: 0.40 x 1.30, X -1.30, -0.65, 0, +0.65, +1.30, centred Y -4.25 (3.6 to 4.9 in from the edge).
- pad 6 (shell, twice): plated slot at X ±2.55, Y -4.20 (4.2 in from the edge, 5.1 apart); land 1.6 x 1.1,
  drill oval 1.1 x 0.6, the long side across the part.
- locating pegs: ø1.1 unplated at X ±2.5, Y -2.0 (5.0 apart, 2.0 in from the edge); the pegs are ø1.0, 0.50 long.
- flange holes: ø1.60 at X ±7.0, Y -1.75, drawn on Dwgs.User with the flange outline (17.0 x 3.5, Y -3.5 to
  0): the flange stands 2.2 to 4.0 above the board, so these are screw positions in the enclosure, not
  holes in the board.
- body on F.Fab: housing 10.0 wide from Y -3.5 to +1.0 (its 0.70 front band 0.30 to 1.00 past the edge), sleeve
  8.50 wide to Y +3.0. The part overhangs the board edge by 3.0 mm (6.50 overall, p.2).

Heights (p.2): flange top 4.0 above the board, flange 1.80 thick (2.2 to 4.0); housing 4.0; the front band
4.65 tall, from 0.30 below the board top to 4.35 (front view 4.65 and 2.20 against side view 1.90); sleeve
8.50 x 3.45; mouth 6.9 x 1.85, centre 1.90 above the board.

The 3D model is built123d from the p.2 drawing (Same Sky's own 3D model link returned their error page on
2026-12-11, from the product page and from their CAD model library alike). Measured from the STEP: sleeve
section 8.5 x 3.45 and mouth 6.9 x 1.85, both centred 1.90 up; flange holes ø1.6 at X ±7.0, Y -1.75; extent
X ±8.5, Y +3.0 (past the edge) to -4.65 (in), Z -0.50 (peg tips) to 4.35. The front band hangs 0.30 below the board
top, in front of the board's edge face, not over the board.

Sources: "Spec p.1" = Specifications table p.1; "Mech p.2" = mechanical drawing and Recommended PCB Layout p.2.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VBUS | passive | - | 30 V | rated 30 Vac, 1.8 A; bus power contact | Spec p.1; Mech p.2 (POS 1) |
| 2 | D- | passive | - | 30 V | rated 30 Vac, 0.5 A; USB 2.0 data | Spec p.1 |
| 3 | D+ | passive | - | 30 V | rated 30 Vac, 0.5 A; USB 2.0 data | Spec p.1 |
| 4 | ID | passive | - | 30 V | rated 30 Vac, 0.5 A; OTG ID | Spec p.1 |
| 5 | GND | passive | - | 30 V | rated 30 Vac, 1.8 A; ground contact | Spec p.1; Mech p.2 (POS 5) |
| 6 | SHELL | passive | - | - | stainless steel shield, the two stakes; not rated for current | Mech p.2 |

Ratings (Spec p.1): rated voltage 30 Vac; rated current pins 1 and 5 1.8 A, pins 2, 3, 4 0.5 A; contact
resistance 30 mΩ max (below 100 mA, 1 kHz); insulation 100 MΩ min at 250 Vdc; withstand 250 Vac for 1 minute;
insertion force 35 N max, withdrawal 8 N min; operating -25 to +85 C; life 10,000 cycles; UL94V-0; IP67.
Reflow peak 245 to 255 C (p.1 profile); reflow within 72 h of opening the bag, else bake 40 C for 10 h loose
or 72 h on the reel (p.1). The O-ring wants 0.40 mm minimum interference with the chassis, 40 % or more
compression (p.3).
