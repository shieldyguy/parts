# SMAJ15A — HJC 400 W unidirectional TVS, 15 V stand-off, DO-214AC (SMA)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) SMAJ Series, Rev 1.1 (printed "Rev:1.1");
  fetched from https://www.lcsc.com/datasheet/lcsc_datasheet_2411041728_hongjiacheng-SMAJ15A_C19077535.pdf,
  same series PDF already filed at ~/tools/parts/SMAJ15CA/datasheet.pdf (identical file, byte-for-byte)
- package: DO-214AC (SMA). Unidirectional ("A" suffix, no "CA"): the package drawing (p.2) marks
  a physical "Cathode Band" on one end, and unlike the bidirectional SMAJ15CA this mark IS the
  electrical cathode.
- supply pin: none
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

Pin numbering: the filed symbol (part.json) gives pin 1 = K (cathode), pin 2 = A (anode) —
confirmed by the symbol's own polyline geometry (triangle apex points left toward the pin-1
side, cathode bar at x=-5 next to the pin-1/K lead at x=-20; anode lead pin-2/A at x=+20 on the
triangle's base side), the standard anode-to-cathode diode symbol convention. No numbered pin
diagram in this datasheet to check against directly (2-terminal part, package drawing shows
only the physical cathode band, not pin numbers) — same situation as the SMAJ15CA and SMBJ26A
siblings already filed. No disagreement to flag.

Use in this design: cathode (pin 1, K) at DIM+ (the 0-10 V dimming terminal), anode (pin 2, A)
at GND. Normal operation reverse-biases the device (DIM+ positive relative to GND, up to the
15 V stand-off); a positive transient above breakdown clamps at VC. A negative excursion at
DIM+ forward-biases the diode (GND now the more positive terminal) and clamps at the forward
drop VF, close to 0 V.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 15 V stand-off | cathode, sits at DIM+; reverse-biased in normal operation, clamps a positive transient above breakdown. VRWM 15 V; VBR min/max 16.7/18.5 V at IT=1 mA; VC(max) 24.4 V at IPP 16.4 A (10/1000 us pulse, non-repetitive, derated above Ta=25 C per Fig.2); IR <=1 uA at VRWM=15V; PPPM 400 W max (10/1000 us) | p.2 Electrical Characteristics table, SMAJ15A row; p.1 Maximum Ratings table (PPPM) |
| 2 | A | passive | - | 3.5 V max forward drop | anode, sits at GND; forward-conducts and clamps a negative excursion at DIM+ close to this drop. VF < 3.5 V at IF=25 A (Note 4: VBR<200V case — this part's VBR is 16.7-18.5 V, so the 3.5 V branch of the 3.5/5.0 V table entry applies, not the 6.5 V branch for VBR>201V); IFSM 40 A max, 8.3 ms single half sine wave, duty <=4 pulses/min (Note 3) | p.1 Maximum Ratings table & footnotes (3)(4) |
| * |  | passive | - | -55 to 150 C | TJ, TSTG junction/storage temperature rating; RthJ-L 30 C/W, RthJ-A 120 C/W; PM(AV) 1.0 W on infinite heat sink at TL=75 C | p.1 Maximum Ratings table |
