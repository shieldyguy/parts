# PESD2CANFD27V-QBZ — Nexperia two-line bidirectional CAN FD ESD clamp, 27 V stand-off, DFN1110D-3

- datasheet: datasheet.pdf — Nexperia PESD2CANFD27V-QB product data sheet, Rev. 30 September 2020
  (LCSC copy; Nexperia dates its revisions; the -QBZ suffix is the tape-and-reel orderable of the same die)
- package: DFN1110D-3 (SOT8015), 1.1 x 1.0 x 0.48 mm, side-wettable flanks. Pins 1 and 2 are
  the two protected lines, pin 3 the common cathode that goes to ground (Table 2 p.2: 1 K1,
  2 K2, 3 CC). Each line is a bidirectional pair; either CAN line goes on either pin (Fig. 11 p.7).
- supply pin: none
- extracted: 2026-09-19

Drafted by Claude from the datasheet, 2026-09-19; Chris to ratify.

A line swings freely inside +/-27 V; past the 28 V minimum breakdown it conducts. 28 V is
under a 24 V industrial supply's 28.8 V top, which is why can-port fits the 36 V sibling
(PESD2CANFD36VQB-QZ) and not this part. The clamp at 1 A (8/20 us) is 44 V max, so whatever
sits on the line behind it must survive 44 V. The filed symbol (part.json, LCSC C3715372)
numbers the pins 1, 2, 3 with no names, the same numbering as the NUP2105L.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | LINE | passive | - | -27 to 27 V working; 44 V max clamping voltage at 1 A | VRWM 27 V (IRM 1 nA typ, 50 nA max there); VBR 28 V min / 38 V max at IR 10 mA; VCL 33 V typ / 44 V max at IPP 1 A (8/20 us); Rdyn 0.8 Ohm typ at 10 A TLP; Fig. 5 reads about 31 V at 1 A and 55 V at 40 A (100 ns TLP, typical); IPPM 2.5 A max (8/20 us); Cd 5.2 pF typ, 6 pF max at +/-2.5 V, 1 MHz, matched to 0.5 %; IEC 61000-4-2 contact 20 kV; ISO 10605 contact 17 kV at 330 pF / 330 Ohm, 20 kV at 150 pF / 330 Ohm, ten pulses; an 8 kV IEC strike clamps to 31.1 V at 30 ns (Fig. 9 p.6) | p.1 Features; Table 5 p.3; Table 6 p.4; Figs. 5-6 p.5; Figs. 9-10 p.6 |
| 3 | CC | ground | - | 0 V | the common cathode of both pairs; to GND | Table 2 p.2 |

Junction 150 C max, ambient -55 to 150 C, storage -65 to 150 C (Table 5 p.3). Peak pulse
power derates linearly to zero at TJ 150 C (Fig. 7 p.5). AEC-Q101 qualified (p.7).
