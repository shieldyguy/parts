# NUP2105LT1G — onsemi dual-line CAN bus TVS, 24 V stand-off, SOT-23

- datasheet: datasheet.pdf — onsemi NUP2105L/D Rev. 5, January 2012 (LCSC copy)
- package: SOT-23, case 318 style 27. Pins 1 and 2 are the two protected lines, pin 3 the
  common that goes to ground (functional diagram, p.1). onsemi's application figure on p.1
  puts CAN_H on pin 1 and CAN_L on pin 2; each line is a bidirectional pair, so either works.
- supply pin: none
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

A line swings freely inside +/-24 V; past the 26.2 V minimum breakdown it conducts. The
clamp at the rated 8 A (8/20 us) is 44 V, so whatever sits on the line behind it must
survive 44 V: the TCAN1044AV beside it in can-port is rated +/-58 V.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | LINE | passive | - | -24 to 24 V working; 44 V max clamping voltage | VRWM 24 V (IR 100 nA max there); VBR 26.2 V min / 32 V max at IT 1 mA; VC 40 V max at IPP 5 A and 44 V max at IPP 8 A (8/20 us); IPP 8.0 A max; CJ 30 pF max line to GND at 0 V, 1 MHz; PPK 350 W per line (8/20 us); IEC 61000-4-2 contact 30 kV; IEC 61000-4-4 40 A (5/50 ns); ISO 7637-3 fast pulses 50 A (5/50 ns) | p.2 Maximum Ratings and Electrical Characteristics; p.1 Features |
| 3 | COM | ground | - | 0 V | the common of both pairs; to GND | p.1 functional diagram |

Junction and storage -55 to +150 C (p.2). The datasheet gives no temperature coefficient
for VBR; a positive one is usual for a part this voltage, which puts a cold part's breakdown
under 26.2 V.
