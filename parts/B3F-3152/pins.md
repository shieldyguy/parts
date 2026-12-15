# B3F-3152 — Omron 6 x 6 mm side-operated tactile switch, projected plunger, SPST-NO, 1.47 N

- datasheet: datasheet.pdf — Omron B3F Tactile Switch, 9 pp. (the copy filed with B3F-4055; the same document covers the B3F-3000 side-operated series)
- package: through-hole, right angle; body 7.3 wide, 7.4 tall over the board, LCSC C231320
- supply pin: none
- extracted: 2026-12-13

Drafted by Claude from the datasheet, 2026-12-13; checked against p.2 (model table), p.3
(ratings, durability, operating characteristics) and p.5 (drawing, PCB holes, terminal
arrangement).

Sources: "p.3" = Ratings and Characteristics; "p.5" = Side-operated, Projected Plunger Type
(B3F-3150, B3F-3152, B3F-3155).

The switch is terminals 1 and 2: pressing joins them (p.5, Terminal Arrangement). Terminals 3
and 4 are the two legs of the metal frame, one piece, drawn to a ground symbol: they hold the
part against the push and may go to ground or stay open; they are not a contact.

Rating 1 to 50 mA, 5 to 24 VDC, resistive (p.3). Operating force 1.47 +-0.49 N {150 +-50 gf},
releasing force 0.49 N min, pretravel 0.25 +0.2/-0.1 mm (p.3). 300,000 operations min at
1.47 N (p.3). -25 to 70 C. Bounce 5 ms max. Not washable.

Mechanical, for the panel and a printed cap (p.5):
- The plunger's end is a 2.4 x 2.4 mm square (+-0.1), 1.8 mm long, on a 3.5 mm round collar.
- The plunger's tip stands 6.15 +-0.2 mm ahead of the terminal row and 3.9 mm ahead of the
  body's front face (the face is 2.25 mm ahead of the terminal row).
- The plunger's axis is 4 mm over the board; the body is 7.4 mm tall and 7.3 mm wide (8.7
  over the frame legs).
- Holes: terminals 1 and 2, 1.0 mm, 4.5 mm apart; frame legs 3 and 4, 1.5 mm, 7.0 mm apart,
  in a row 2.5 mm behind the terminals.

Panel origin filed (`parts origin`, feature button): the plunger's tip on its axis.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 24 V | one side of the contact; 50 mA | p.3, p.5 |
| 2 | 2 | passive | - | 24 V | the other side of the contact | p.3, p.5 |
| 3,4 | 3, 4 | passive | - | - | the frame's two legs, one node; ground or open | p.5 |
