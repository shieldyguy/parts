# SMAJ30CA — HJC 400 W bidirectional TVS, 30 V stand-off, DO-214AC (SMA)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) SMAJ Series, Rev 2.2 (LCSC copy);
  a newer revision than the Rev 1.1 filed with SMAJ15CA
- package: DO-214AC (SMA). Bidirectional (CA): pins 1 and 2 are interchangeable; the
  outline's cathode band (p.2) is shared with the unidirectional parts and means nothing
  electrically here.
- supply pin: none
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Nothing conducts below the 33.3 V minimum breakdown, so a line tied to a 24 V rail, even at
its +20% top of 28.8 V, stays off this part. The clamp at the rated 8.3 A (10/1000 us) is
48.4 V: parts behind it must survive that.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | - | passive | - | -30 to 30 V working; 48.4 V max clamping voltage | VRWM 30 V (IR 1 uA max there); VBR 33.3 V min / 36.8 V max at IT 1 mA; VC 48.4 V at IPP 8.3 A (10/1000 us); PPPM 400 W (10/1000 us), about 2 kW for a 50 us pulse on Fig.1; capacitance for a bidirectional part near 33 V breakdown reads several hundred pF at 0 V on Fig.4 (typical curve only) | p.3 Electrical Characteristics, SMAJ30CA row; p.1 Maximum Ratings; p.4 Fig.1 and Fig.4 |

Junction -55 to +150 C; pulse ratings derate linearly from 25 C to zero at 150 C (p.4 Fig.2).
