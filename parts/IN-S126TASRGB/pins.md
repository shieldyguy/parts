# IN-S126TASRGB — Inolux side-view RGB LED, common anode, 1206 PCB type (3.2 x 1.5 x 1.0 mm)

- datasheet: datasheet.pdf — Inolux IN-S126TASRGB, v1.1, 2020-09-30 (LCSC copy, C6577917)
- package: side-view 1206 "PCB type", 4 pads. Figure 1 p.1 (recommended solder pattern) numbers the
  pads 3, 1, 2, 4 left to right with the lens toward the reader; the circuit diagram p.1 gives pin 3
  com+ (common anode), 1 B, 2 G, 4 R, and the bottom view of Figure 2 labels the columns "3 com+, 1B,
  2G, 4R" in the same order.
- supply pin: none
- extracted: 2026-12-11

Drafted by Claude from the datasheet, 2026-12-11.

The light leaves toward the footprint's +Y: with the part at 0 degrees, that is down the screen in
KiCad, away from pads 1 and 2. Pads 3 and 4 sit at the ends on the X axis; pads 1 and 2 sit
behind the body, toward -Y. The lens is a R1.0 half-disc on the front face of the 0.5 mm substrate:
the part reaches from Y -0.25 (back face) to Y +1.25 (lens tip) and stands 1.0 mm tall. To fire
toward a neighbour or a diffuser on the board's +X side, turn the footprint 90 degrees
counter-clockwise (KiCad's +90): the lens then faces +X. The footprint draws the lens on silk with an
arrow pointing the way the light goes, and a bar beside pad 3 (the anode) where the drawing's
polarity mark sits.

Footprint pads as filed (mm, footprint frame, Y down), from Figure 1 p.1: pad 3 at (-1.40, 0),
0.60 x 0.90; pad 1 at (-0.45, -0.325), 0.60 x 0.55; pad 2 at (0.45, -0.325), 0.60 x 0.55; pad 4 at
(1.40, 0), 0.60 x 0.90. Outer span 3.4, inner gap between pads 3 and 4 2.2, pads 1 and 2 span 1.5
with a 0.3 gap. The 3D model is an envelope built from Figure 2, not the maker's.

Sources: "AMR p.2" = Absolute Maximum Rating at 25 C, p.2; "EC p.2" = Electrical Characteristics
at 25 C, p.2; "Fig.1 p.1" = recommended solder pattern; "CD p.1" = the circuit diagram beside
Figure 2.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 3 | A | passive | - | - | common anode (com+) of all three dies; carries the sum of the three cathode currents, 25 mA each continuous | CD p.1; Fig.1 p.1 |
| 4 | KR | passive | - | 5 V max reverse (VR) | IF 25 mA continuous, IFP 70 mA (1/10 duty, 0.1 ms), Pd 75 mW; red, AlInGaP: VF at 20 mA typ 1.6 V, max 2.6 V; λD 615-630 nm, λP 625 nm; IV at 20 mA 150 min, 250 typ, 350 max mcd | CD p.1; AMR p.2; EC p.2 |
| 2 | KG | passive | - | 5 V max reverse (VR) | IF 25 mA continuous, IFP 100 mA (1/10 duty, 0.1 ms), Pd 75 mW; green, InGaN: VF at 20 mA typ 2.8 V, max 3.6 V; λD 515-530 nm, λP 523 nm; IV at 20 mA 700 min, 1100 typ, 1500 max mcd | CD p.1; AMR p.2; EC p.2 |
| 1 | KB | passive | - | 5 V max reverse (VR) | IF 25 mA continuous, IFP 100 mA (1/10 duty, 0.1 ms), Pd 75 mW; blue, InGaN: VF at 20 mA typ 2.8 V, max 3.6 V; λD 461-470 nm, λP 470 nm; IV at 20 mA 150 min, 200 typ, 300 max mcd | CD p.1; AMR p.2; EC p.2 |

Absolute maxima (AMR p.2): per colour Pd 75 mW, IF 25 mA, IFP 70 mA red and 100 mA green and blue
(1/10 duty, 0.1 ms pulse); VR 5 V; operating -30 to +85 C; storage -40 to +90 C. Viewing angle
2θ½ 120 degrees (EC p.2). The ordering table p.5 prints different typical VF (2.0 V red, 3.2 V green
and blue at 20 mA) from the EC table p.2; the figures above are the EC table's. MSL 2 (reliability
table p.11). Reflow: lead-free profile p.9; rework under 260 C within 5 s (p.10).
