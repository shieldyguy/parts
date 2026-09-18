# SMAJ24CA — HJC 400 W bidirectional TVS, 24 V stand-off, 38.9 V clamp, DO-214AC (SMA)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) SMAJ Series, Rev 1.1 (printed "Rev:1.1"; the same
  series datasheet SMAJ15CA carries)
- package: DO-214AC (SMA), 2-terminal. Bidirectional (CA suffix): the two terminals are interchangeable.
  The filed symbol (part.json, LCSC C19077542) names pin 1 C and pin 2 A; on the CA part those names
  carry no polarity, and the "Cathode Band" on the p.2 package drawing is shared by the whole SMAJ
  family drawing.
- supply pin: none
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Every number below is the SMAJ24CA row, bidirectional marking XZ (Electrical Characteristics p.2).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | C, A | passive | - | 38.9 V max clamping voltage either polarity; 24 V stand-off; 26.7-29.5 V breakdown at 1 mA | VRWM 24 V with IR 1 µA max; VBR 26.7 min / 29.5 max at IT 1 mA; VC 38.9 V at IPP 10.3 A (10/1000 µs, non-repetitive, derated above Ta 25 C per Fig. 2); PPPM 400 W; PM(AV) 1.0 W at TL 75 C | p.2 Electrical Characteristics, SMAJ24CA row; p.1 Maximum Ratings |

Junction and storage temperature -55 to +150 C; RθJ-L 30 C/W, RθJ-A 120 C/W (p.1, Maximum Ratings).

38.9 V is the voltage across the part at the full rated 10.3 A pulse. A rail it guards sees up to
38.9 V during a surge, so the part behind it needs a 40 V rating or better; its value is that nothing
it guards reaches the next absolute maximum up.
