# HF46F-G/5-HS1 — Hongfa HF46F-G miniature power relay, SPST-NO (1 Form A), 5 VDC coil, AgNi contact

- datasheet: datasheet.pdf — Hongfa HF46F-G, 2017 Rev. 1.00, in Chinese (3 pages, printed 82 to 84; the pages cited are the printed ones). 5 is the coil voltage, H one normally open contact, S plastic sealed, 1 the type 1 pin layout; no T after it means AgNi, no G no gold plating, no F insulation class B (p.83)
- package: THT, 20.5 x 7.0 x 15.3 mm, 4 pins — matches the filed footprint RELAYS-TH_HF46F-G-XX-HS1-XXX (11.5, 7 and 4.7 mm between holes; p.83 draws them from below, the footprint is from above)
- supply pin: none (coil 1 and 6)
- extracted: 2026-12-27

Drafted by Claude from the datasheet, 2026-12-27. The datasheet prints no pin numbers: 1, 2, 3 and 6 are the filed symbol's and footprint's, placed on the maker's hole and wiring drawings (p.83) by position.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | COIL | passive | in | 5 V rated; 6.5 V max, for a short time only | 125 Ω ±10 % at 23 C, about 200 mW (40 mA at 5 V, 44 mA at the low end of the resistance); must operate 3.75 V max, must release 0.25 V min. No polarity is marked. Operate 10 ms max, release 10 ms max at rated voltage, initial values | p.82 (coil table and its note, performance table); p.83 (wiring diagram) |
| 2 | NO contact, fixed side | passive | - | 30 VDC / 277 VAC max switching voltage | open to pin 3 with the coil off, closed with it on. Resistive rating 7 A at 250 VAC / 30 VDC and 10 A at 250 VAC / 30 VDC; max switching current 10 A, max switching power 300 W / 2770 VA; contact resistance 100 mΩ max (measured at 1 A, 6 VDC), initial | p.82 (contact table); p.83 (wiring diagram) |
| 3 | NO contact, moving side | passive | - | as pin 2 | the arm in the wiring diagram; ratings as pin 2 | p.82; p.83 |
| 6 | COIL | passive | in | as pin 1 | the other end of the coil, 4.7 mm from pin 1 | p.82; p.83 |

Other figures: between coil and contacts 4,000 VAC for 1 min and 10 kV surge (1.2/50 µs), across the open contact 1,000 VAC for 1 min; insulation 1,000 MΩ at 500 VDC; ambient -40 to 85 C (p.82). Life: 5 million mechanical operations; AgNi 50,000 at 7 A 250 VAC resistive (105 C, 3 s on, 3 s off) and 10,000 at 10 A 250 VAC resistive (85 C, 1 s on, 9 s off) (p.82). Lamp, capacitive and motor loads, with their inrush: the maker recommends the AgSnO2 contact (-HS1T), which this part is not (p.83, note 3). Coil rise at rated voltage about 40 K with 10 A in the contact, 32 K with 7 A (read from the curve, p.84). The recommended holes are 1.1 mm (p.83); the filed footprint has 1.1 mm at pins 2 and 3 and 1.0 mm at the coil pins, whose leads are 0.4 mm. Not in the datasheet: coil inductance, release time with a diode or clamp across the coil, a life figure for a DC load, a minimum load for the unplated contact, bounce time.
