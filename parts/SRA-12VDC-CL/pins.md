# SRA-12VDC-CL — Songle SRA 12 V DC relay, form C (SPDT), 0.60 W coil, through hole

- datasheet: datasheet.pdf — Ningbo Songle Relay, SRA series (single changeover, 10A/20A)
- package: Plugin, 16 x 12.4 mm, 5 pins
- supply pin: none
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21. The datasheet numbers no pins; it draws the form C wiring in a bottom view (p.2). The filed footprint, seen from the top, has COM (pad 5) alone on one side, the coil (pads 3, 4) 2.5 mm in from it, and the two contacts (pads 1, 2) 12.7 mm across, as the drawing's 2.5 and 12.7 dimensions place them. Mirroring the bottom view to the top, pad 2 is the contact the arm rests on (NC) and pad 1 the open one (NO); the filed symbol draws the arm resting on pin 2, so the symbol and the footprint agree. The symbol's pins are named by number only. Coil is not polarized.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 3 | 3 (coil) | passive | - | 12 V nominal, 13.2 V max (110%) | coil end; 240 ohm +-10%, 50 mA at 12 V, 0.60 W (L); must operate 9 V (75% max), must release 1.2 V (10% min); operate and release 10 ms max | Coil table p.1 |
| 4 | 4 (coil) | passive | - | as pin 3 | other coil end | Coil table p.1; wiring p.2 |
| 5 | 5 (COM) | passive | - | 125 VAC, 10 A | common contact; 10 A 125 VAC max switching, 20 A 14 VAC, 1250 VA max; contact resistance 100 mohm max (1 A 6 VDC); coil to contact 1500 VAC 1 min | Contact ratings p.1; UL p.2 |
| 2 | 2 (NC) | passive | - | as pin 5 | normally closed contact; open contacts 500 VAC 1 min | wiring p.2 |
| 1 | 1 (NO) | passive | - | as pin 5 | normally open contact | wiring p.2; UL p.2 |

Ambient -40 to +85 C (p.1). The UL block (p.2) lists 10 A and 5 A at 125 VAC without saying which contact each is. Holes in the maker's drawing are 1.3 mm; the filed footprint drills 1.6 mm.
