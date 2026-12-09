# MICRO-ZD-102PWB — HDGC micro-USB type B plug, horizontal, sunk into a notch in the board's edge

- datasheet: datasheet.pdf — HDGC drawing MICRO-ZD-102PWB, rev A0, 2016-03-12 (one sheet)
- package: five surface-mount tails at 1.20 mm pitch, two shell legs through slots, two locating pegs
- supply pin: none
- extracted: 2026-12-09

Drafted by Claude from the maker's drawing, 2026-12-09. The drawing is the whole datasheet. The plug is 11.3 mm long, 6.85 mm wide and 1.80 mm thick; 8.8 mm of it stands past the board's edge, in a notch 6.85 mm wide (the footprint draws the notch on Dwgs.User; the board's outline has to cut it). The tails lie on the plug's centre plane: the drawing dimensions their soldering face 0.90 mm from the shell's face, so the plug's centre is level with the board's top face and the shell reaches 0.9 mm above and 0.9 mm below it. The side views read 0.70 to 0.90 mm at screen scale, so allow 0.2 mm on that height until a sample is measured. The shell legs go down on the wide flat side of the plug; the chamfered side faces up, away from the board. Contact current 2.0 A on pins 1 and 5, 1.0 A on pins 2 to 4; 30 V AC rms; contact resistance 50 milliohm max; 5000 mating cycles; -20 to 85 C. Korean Hroparts U-G-M5WS-W-01 (C283546) uses the same board pattern. The 3D model is an envelope built from this drawing, not the maker's.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VBUS | power | - | 30 V AC rms rating | 2.0 A | drawing: Pin Assignments, note 3 |
| 2 | D- | passive | bidir | 30 V AC rms rating | 1.0 A | drawing: Pin Assignments, note 3 |
| 3 | D+ | passive | bidir | 30 V AC rms rating | 1.0 A | drawing: Pin Assignments, note 3 |
| 4 | ID | passive | - | 30 V AC rms rating | 1.0 A; brought out to its own pad | drawing: Pin Assignments, note 3 |
| 5 | GND | power | - | - | 2.0 A | drawing: Pin Assignments, note 3 |
| 6 | SHELL | passive | - | - | shell leg, plated slot 0.45 x 1.4 mm | drawing: Recommended PCB Layout |
| 7 | SHELL | passive | - | - | shell leg, plated slot 0.45 x 1.4 mm | drawing: Recommended PCB Layout |
