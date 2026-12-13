# XUBF-1063D-0311 — Lian Xin USB 2.0 Type-A receptacle, right angle, short body (10.0 deep, 6.3 tall), through hole

- datasheet: datasheet.pdf — Lian Xin drawing XUBF-1063D-0311, rev A/0, 2015-06-09 (LCSC copy, C7527653), one sheet
- package: single USB-A receptacle, four contacts at 2.5 / 2.0 / 2.5 (7.0 across) in one row, two flat
  shell legs at the front, 12.90 apart, 7.20 in front of the contact row.
- supply pin: none
- extracted: 2026-12-11

Drafted by Claude from the datasheet, 2026-12-11.

Footprint as filed (mm, footprint frame, Y down; origin on the centreline at the mouth face, filed as the panel
feature `plug`; the mouth points +Y, down the screen; pin 1 at -X, the viewer's left looking into the mouth
with the tongue up). EasyEDA's footprint, checked against the drawing's PCB layout:
- contacts 1..4 at X -3.5, -1.0, +1.0, +3.5, Y -9.70; pins 1 and 4 oval drill 1.4 x 0.9 on 2.0 x 1.5
  lands, pins 2 and 3 drill 0.9 on 1.52 lands (drawing: 1.40 oval, ø0.90).
- shell legs (5, 6) at X ±6.45, Y -2.50: slot drill 0.6 x 1.6, land 1.2 x 2.3 (drawing: 0.60 x 1.60, 12.90
  apart, 7.20 from the contact row).
- the mouth face (Dwgs.User line) is Y 0, 2.5 in front of the shell legs; the body reaches back to Y -10.0.
  The drawing names no board edge: with the board's edge on that line the body does not overhang; set the
  part back from the edge by the insert's wall.
- heights (side view): 6.3 to the top of the shell; shell 13.1 x 5.7 from 0.6 to 6.3 above the board; the
  opening 12.5 x 5.1, centre 3.45 above the board; pins 2.7 below the board top.

3D model: EasyEDA's STEP, seated by `parts get`. Measured from the STEP: shell 13.10 wide, 0.60 to 6.30 above
the board, opening 12.5 x 5.1; body 10.0 deep; legs and pins to 2.7 below; the four tails land in the four
contact holes and the shell legs in the slots (parts look). It carries EasyEDA's logo on the shell top.

Sources: "Spec" = the specifications block of the drawing; "Layout" = its PCB layout view.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VCC | passive | - | 30 V | VBUS; 5 A per contact, 30 V DC rated | Spec; Layout |
| 2 | D- | passive | - | 30 V | data; not used on a power-only port | Spec |
| 3 | D+ | passive | - | 30 V | data; not used on a power-only port | Spec |
| 4 | GND | passive | - | 30 V | ground; 5 A per contact | Spec |
| 5 | GND | passive | - | - | shell leg | Layout |
| 6 | GND | passive | - | - | shell leg | Layout |

Ratings (Spec): current 5 A per contact; 30 V DC; contact resistance 30 mΩ max; withstand 500 V AC; insulation
1000 MΩ min; mating force 3.57 kgf max, unmating 1.02 kgf min; terminal retention 1.0 kgf min. Contacts copper
alloy C5191/7025, gold in the mating area, tin on the tails; shell C2680/SPCC, nickel 80 µin. The drawing
gives no durability or temperature range; JLC lists 3,000 cycles and -40 to +85 C, not from the maker's sheet.
