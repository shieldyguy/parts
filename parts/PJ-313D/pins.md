# PJ-313D — SHOU HAN 3.5 mm stereo (TRS) jack, SMD right angle, barrel nose, no switches

- datasheet: datasheet.pdf — SHOU HAN PJ-313D drawing (2020-08-24) and specification for approval, 6 pp. (LCSC's copy, C668608)
- package: SMD, body 14.0 x 6.0 x 5.0 mm plus a 2.5 mm ø5.0 nose; two ø1.1 locating pegs
  (ø1.4 holes); filed footprint AUDIO-SMD_PJ-313D-2, pads 1-3 doubled each side
- supply pin: none
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against p.1 (drawing) and p.2 (ratings).

Sources: "p.1" = the drawing: dimensions, P.C.B layout, schematic; "p.2" = specification
(DC 30 V 0.5 A, -30 to 70 C).

The drawing's schematic names the three contacts A, B, C: A on the sleeve bar, B the ring's
V contact, C the tip's hook contact; the P.C.B layout puts A 1.8 mm behind the body's front
face, B 3.2 mm behind A, C 3.5 mm behind B (the tip contact sits at the back, where the plug's
tip lands). The filed symbol numbers them 1, 2, 3 and its footprint puts pad 1 nearest the
mouth, so 1 = A sleeve, 2 = B ring, 3 = C tip.

Panel origin filed (`parts origin`, feature plug): the nose tip on the plug axis. The nose
stands 2.5 mm ahead of the body's front face (p.1), against PJ-3136-B's 2.5 mm (its drawing)
or 2.6 (the dock brief's figure), so the same 2.5 mm overhang reaches through a back panel.
The plug axis runs along the footprint's Y (PJ-3136-B's runs along X): a board moving from one
to the other turns the part 90 degrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 30 V | A, sleeve; nearest the mouth; two pads, one each side | p.1; p.2 |
| 2 | 2 | passive | - | 30 V | B, ring | p.1; p.2 |
| 3 | 3 | passive | - | 30 V | C, tip; at the back of the body | p.1; p.2 |
