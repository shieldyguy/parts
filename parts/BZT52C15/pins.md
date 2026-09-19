# BZT52C15 — 15 V zener diode, SOD-123

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) BZT52 series, Rev 2.1 (printed "Rev:2.1" in every page footer)
- package: SOD-123, 2-terminal
- supply pin: none
- extracted: 2026-09-09
- repaired: 2026-09-15 — the zener voltage band now leads both limit cells

Drafted by Claude from the datasheet, 2026-09-09; repaired 2026-09-15; Chris to ratify.

The series datasheet covers BZT52C2V0 through BZT52C75. Every number below is the
BZT52C15 row, marking WJ.

Pin 1 is the cathode on the filed part, not on a datasheet pinout. The datasheet numbers
neither terminal: its only polarity statement is p.1 Mechanical Data, "Polarity: Cathode
line denotes the cathode end", and the package outline on p.4 dimensions the body without
printing pin numbers or a band. The filed symbol (part.json, LCSC C19077412) names pin 1 K
and pin 2 A and draws the zener bar with the triangle's apex on the pin-1 side, the
triangle's base toward pin 2; the footprint puts its silk band on the pad-1 end. Symbol and
footprint agree and nothing numbered in the datasheet competes with them — so this is
convention-matched, with no independent numbered source to catch a disagreement against.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 14.25 to 15.75 V zener voltage; 10.5 V reverse stand-off | cathode. Vz min/nom/max 14.25/15/15.75 V at Izt 5 mA; Zzt 30 ohm at Izt 5 mA; Zzk 200 ohm at Izk 1.0 mA; Ir 0.1 uA at Vr 10.5 V, which is where leakage is specified rather than a rated maximum; tempco 9.2 to 13.0 mV/C | p.2 Electrical Characteristics, BZT52C15 row (marking WJ) |
| 2 | A | passive | - | 14.25 to 15.75 V zener voltage across the part; 10.5 V reverse stand-off | anode, the return terminal — the band stands cathode-to-anode. Forward direction, anode positive: Vf 0.9 V at If 10 mA. Pd 350 mW is the whole part's, and the zener current has to be set outside it | p.2 Electrical Characteristics, BZT52C15 row (marking WJ); p.1 Maximum Ratings (Vf, Pd) |

Junction and storage temperature -55 to +150 C; RθJ-A 357 C/W typical; Pd 350 mW (p.1,
Maximum Ratings). These stay out of the Swing / Limit column — a temperature there
resolves as volts.

On the CleanPAP test board this is D3 in the POWERIN block: cathode on +24V, the protected
rail at the AO4407A's source, and anode on POWERIN_GATE with R24 (100 kΩ) to ground. It
clamps Vgs so a 24 V input cannot pull the gate past the FET's gate rating; 15.75 V is the
worst case the band allows.
