# BZT52C3V9 — HJC 3.9 V zener diode, SOD-123

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) BZT52 series, Rev 2.1 (printed "Rev:2.1" in every page
  footer; the same series datasheet BZT52C15 carries)
- package: SOD-123, 2-terminal
- supply pin: none
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

The series datasheet covers BZT52C2V0 through BZT52C75. Every number below is the BZT52C3V9 row,
marking W5 (p.2).

Pin 1 is the cathode on the filed part, not on a datasheet pinout: the datasheet's only polarity
statement is p.1 Mechanical Data, "Cathode line denotes the cathode end". The filed symbol (part.json,
LCSC C19077398) names pin 1 K and pin 2 A, as BZT52C15 from the same maker does.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 3.71 to 4.10 V zener voltage | cathode. Vz min/nom/max 3.71/3.9/4.10 V at Izt 5 mA; Zzt 90 ohm at 5 mA; Zzk 600 ohm at Izk 1.0 mA, so below 1 mA the knee is soft and the voltage sits lower; Ir 3 µA max at Vr 1.0 V; tempco -3.5 to 0 mV/C | p.2 Electrical Characteristics, BZT52C3V9 row (marking W5) |
| 2 | A | passive | - | 3.71 to 4.10 V zener voltage across the part | anode, the return terminal; Vz is at Izt 5 mA. Forward direction, anode positive: Vf 0.9 V at If 10 mA. Pd 350 mW for the whole part | p.2 Electrical Characteristics, BZT52C3V9 row; p.1 Maximum Ratings (Vf, Pd) |

Junction and storage temperature -55 to +150 C; RθJ-A 357 C/W typical (p.1, Maximum Ratings).

As a clamp on a threshold pin that runs near 1.2 V, the 3 µA leakage at 1.0 V is what the divider has
to swamp: through the divider's top resistance it shifts the threshold by 3 µA x that resistance.
