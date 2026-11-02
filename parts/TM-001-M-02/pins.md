# TM-001-M-02 — XKB 6x6 mm SMD tact switch with a red LED, momentary, 7.2 mm tall

- datasheet: datasheet.pdf — XKB drawing TM-001-M-X, sheet 1/1, rev A0 (LCSC C2884870)
- package: SMD, 6.8 x 6 mm body, 9 mm over the leads, 7.2 mm tall
- extracted: 2026-11-02, from the drawing itself (circuit diagram, land pattern, 3D view)

Every pin's role is on the maker's drawing: the circuit diagram numbers 1-6, the land
pattern marks the LED pads "6+" and "5-", and the 3D view marks pin 5 "Color the negative
electrode pin".

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | SW_A | passive | - | contact rating not on the drawing (JLC lists 50 mA, 12 V) | tied to 2 inside (one vertical line in the circuit diagram) | TM-001-M-X circuit diagram |
| 2 | SW_A | passive | - | as 1 | tied to 1 | TM-001-M-X circuit diagram |
| 3 | SW_B | passive | - | as 1 | tied to 4; the momentary contact closes 1/2 to 3/4 | TM-001-M-X circuit diagram |
| 4 | SW_B | passive | - | as 1 | tied to 3 | TM-001-M-X circuit diagram |
| 6 | LED_A | passive | in | IF 20 mA (recommended 20 mA); VR 5 V | LED anode, "6+" on the land pattern | TM-001-M-X LED table, land pattern |
| 5 | LED_K | passive | out | Vf red 1.7 V typ, 2.4 V max at 20 mA | LED cathode, "5-" on the land pattern | TM-001-M-X LED table, land pattern, 3D view |
