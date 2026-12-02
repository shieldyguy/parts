# JS102011SAQN — C&K JS series sub-miniature slide switch, SPDT, right angle gullwing, silver contacts

- datasheet: datasheet.pdf — C&K JS Series Sub-Miniature Slide Switches, 22 Sep 22 (the web archive's copy of C&K's own file; ckswitches.com refused a fetch on 2026-12-01)
- package: surface mount, body 9.0 x 3.6 mm, 3.5 mm high, three gullwing terminals at 2.5 mm, two locating posts
- supply pin: none
- extracted: 2026-12-02

A mechanical contact: the limit is what the contacts switch, not a voltage a pin survives.
The footprint is JLC's (C221660). Against the datasheet's hole layout on p.5 it matches: three
1.2 x 2.5 mm pads at 2.5 mm, two holes 6.8 mm apart and 4.0 mm from the pads' outer edge; the
holes are 1.0 mm where the datasheet draws 0.9 mm.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 30 V max | switches 0.3 A at 6 V DC, or 0.1 A at 30 V DC; joined to 2 with the actuator in position b | p.1, p.5 |
| 2 | 2 | passive | - | 30 V max | switches 0.3 A at 6 V DC, or 0.1 A at 30 V DC; the common contact (C on the circuit diagram) | p.1, p.5 |
| 3 | 3 | passive | - | 30 V max | switches 0.3 A at 6 V DC, or 0.1 A at 30 V DC; joined to 2 with the actuator in position a | p.1, p.5 |

Non-shorting (break before make). Contact resistance 70 milliohm max; insulation resistance
100 megohm min at 500 V; dielectric strength 500 V AC min at sea level; 5,000 make-and-break
cycles; operating -40 to 85 C; actuator travel 2.0 mm. The datasheet gives no actuation force.
The two unnumbered footprint holes take the locating posts and connect to nothing.
