# TS-1187A-B-A-B — XKB 5.1 x 5.1 mm SMD tact switch, SPST, 1.6 N, H 1.5 mm

- datasheet: datasheet.pdf — XKB TS-1187A-X-X-X drawing, Revision A0 (LCSC copy, LCSC2304140030; one scanned page)
- package: SMD-4P 5.1 x 5.1 mm. Terminals A (top left), B (top right), C (bottom left), D (bottom right) in the top view; the filed symbol numbers them 1 A, 2 B, 3 C, 4 D.
- supply pin: none
- extracted: 2026-08-30
- footprint origin: the button's centre (10/3, `parts origin`, no shift), from the top view and P.C.B LAYOUT: the 2.0 mm keystake on the 5.1 mm body's centrelines, the four pads symmetric about them.

Drafted by Claude from the datasheet, 2026-08-30; Chris to ratify.

The circuit diagram bonds A to B and C to D inside the switch; pressing joins
the AB pair to the CD pair. Same-row terminals are one node, same-column
terminals are the two sides of the contact. Wire A to C (or A to D, B to C,
B to D); A to B is a permanent short (a reviewer misread this on pier 8/30).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | A, B | passive | - | 12 V, 50 mA | one node, bonded inside; contact resistance 100 mR max, 100k cycles | DS p.1 circuit diagram, specification |
| 3,4 | C, D | passive | - | 12 V, 50 mA | the other node, bonded inside | DS p.1 circuit diagram, specification |
