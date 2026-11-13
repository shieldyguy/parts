# RS6011SP6003 — 10 kΩ linear slide pot, 60 mm travel, Super P Fader

- datasheet: datasheet.pdf — Alps Alpine RS6011_P Super P Fader, catalog pp.408-409, no revision printed
- package: through hole, 75 mm body, 3 terminals, 3 dummy lugs and 2 locating holes
- supply pin: none (a passive)
- extracted: 2026-11-13

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 10 V DC max across 1 and 3 | resistor end, beside the wiper terminal; 0.2 W rated, single gang (PDF p.4) | terminal layout and circuit, PDF p.2; drawing PDF p.1 |
| 2 | 2 | passive | - | 10 V DC max | wiper | terminal layout and circuit, PDF p.2 |
| 3 | 3 | passive | - | 10 V DC max across 1 and 3 | resistor end, alone at the far end of the body; the lever toward this end takes the wiper to pin 3 | terminal layout and circuit, PDF p.2; taper curve, PDF p.3 |
| * | L | nc | - | - | the three lug terminals 1', 2', 3': on the single gang RS6011SP they are lugs, not a second element | drawing note p.408 (PDF p.1) |
| 4,5 | - | nc | - | - | the two 2 mm locating holes, no terminal | drawing p.408 (PDF p.1) |

Taper 1B (linear), 10 kΩ, travel 60 mm: product table p.408 (PDF p.1). Operating force 0.5 N nominal, 30,000 cycles, -10 to +60 °C: PDF p.1. Which of 1 and 3 is which end is this sheet's own terminal layout (PDF p.2): 1 and 3 the ends, 2 the wiper.
