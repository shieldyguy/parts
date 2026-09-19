# PESD5V0S2BT,215 — Nexperia two-line bidirectional ESD clamp, 5 V stand-off, SOT-23

- datasheet: datasheet.pdf — Nexperia PESD5V0S2BT product data sheet, Rev. 23 August 2018 (Nexperia dates its revisions)
- package: TO-236AB (SOT23). Pins 1 and 2 are the two protected lines, pin 3 the common that
  goes to ground (Table 2 p.2: 1 K1, 2 K2, 3 K "double cathode"). Each line is a
  back-to-back pair to pin 3, so either line takes either polarity.
- supply pin: none
- extracted: 2026-09-19

Drafted by Claude from the datasheet, 2026-09-19; Chris to ratify.

A shunt to ground, not a pass-through: the line connects to pin 1 or 2 and goes on to the
circuit on the same net. The filed symbol (part.json, LCSC C49338) numbers the pins 1, 2, 3
with no names. A line swings freely inside +/-5 V; past the 5.5 V minimum breakdown it
conducts. The clamp at the rated 12 A (8/20 us) is 14 V, so whatever sits on the line behind
it must survive 14 V for the pulse, or a series resistor must hold its current.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | LINE | passive | - | -5 to 5 V working; 14 V max clamping voltage | VRWM 5 V (IRM 5 nA typ, 100 nA max there); VBR 5.5 V min / 9.5 V max at IR 1 mA; VCL 10 V max at IPP 1 A and 14 V max at IPPM 12 A (8/20 us); rdif 50 Ohm max at 1 mA; Cd 35 pF typ, 45 pF max at 0 V, 1 MHz, falling to about 23 pF at 5 V (Fig. 5); PPPM 130 W per diode at 8/20 us, derated linearly to zero at TJ 150 C (Fig. 4); IEC 61000-4-2 contact 30 kV, HBM 10 kV, ten pulses | p.1 Features; Table 5 p.3; Table 6 p.4; Figs. 4-5 p.4-5 |
| 3 | K | ground | - | 0 V | the common of both pairs; to GND | Table 2 p.2 |

Junction 150 C max, ambient -55 to 150 C, storage -65 to 150 C (Table 5 p.3). Leakage rises
about tenfold from 85 to 150 C (Fig. 6 p.5). Nexperia's clamped 1 kV waveform (Fig. 7 p.6)
settles near 10 V within 50 ns. AEC-Q101 qualified (p.7).
