# PESD2CANFD36VQB-QZ — Nexperia two-line bidirectional CAN FD ESD clamp, 36 V stand-off, DFN1110D-3

- datasheet: datasheet.pdf — Nexperia PESD2CANFD36VQB-Q product data sheet, Rev. 4 January 2024
  (Nexperia dates its revisions; the -QZ suffix is the tape-and-reel orderable of the same die)
- package: DFN1110D-3 (SOT8015), 1.1 x 1.0 x 0.48 mm, side-wettable flanks. Pins 1 and 2 are
  the two protected lines, pin 3 the common cathode that goes to ground (Table 2 p.2: 1 K1,
  2 K2, 3 CC). Nexperia's application figure (Fig. 9 p.6) puts one CAN line on each; either
  works, each is a bidirectional pair.
- supply pin: none
- extracted: 2026-09-19

Drafted by Claude from the datasheet, 2026-09-19; Chris to ratify.

A line swings freely inside +/-36 V; past the 37 V minimum breakdown it conducts. Nexperia
gives no maximum clamping voltage, only typicals: 43 V at 1 A (8/20 us), 55 V at 16 A
(100 ns TLP). The filed symbol (part.json, LCSC C25652470) numbers the pins 1, 2, 3 with
no names, the same numbering as the NUP2105L and the PESD2CANFD27V-QBZ, so it drops into
either one's net lines.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | LINE | passive | - | -36 to 36 V working; 43 V typ clamping at 1 A | VRWM 36 V (IRM 1 nA typ, 50 nA max there); VBR 37 V min / 41 V typ / 47 V max at IR 10 mA; VCL 43 V typ at IPP 1 A (8/20 us) and 55 V typ at 16 A (100 ns TLP), no maximum given; Fig. 7 reads about 41 V at 0.3 A and 50 V at 3 A (8/20 us, typical); Rdyn 1.1 Ohm typ at 10 A TLP; IPPM 2.3 A max (8/20 us); Cd 5.4 pF typ, 6 pF max at +/-2.5 V, 1 MHz, matched to 0.5 %; IEC 61000-4-2 contact 20 kV; ISO 10605 contact 20 kV at 330 pF / 330 Ohm and at 150 pF / 330 Ohm, ten pulses; ISO 7637-2 pulse 2a 55 V, pulses 3a/3b +/-300 V | p.1 Features; Table 5 p.3; Table 6 p.4; Figs. 5-8 p.5 |
| 3 | CC | ground | - | 0 V | the common cathode of both pairs; to GND | Table 2 p.2 |

Junction 150 C max, ambient -55 to 150 C, storage -65 to 150 C (Table 5 p.3). AEC-Q101
qualified (p.6). Nexperia's own layout rules (p.6): at the connector, shortest path to the
line, shortest return to ground, no shared transient return.
