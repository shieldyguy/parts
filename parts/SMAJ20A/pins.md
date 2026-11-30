# SMAJ20A — GOODWORK 400 W unidirectional TVS, 20 V stand-off, 32.4 V clamp, DO-214AC (SMA)

- datasheet: datasheet.pdf — GOODWORK SMAJ Series, REV 2.0, 2025 JAN
- package: DO-214AC (SMA), 2-terminal. The colour band is the cathode (Mechanical Data p.1). The
  filed symbol (part.json, LCSC C908772) names pin 1 C and pin 2 A.
- supply pin: none
- extracted: 2026-11-30

Drafted by Claude from the datasheet, 2026-11-30; Chris to ratify.

Every number is the SMAJ20(C)A row, unidirectional marking BV (table p.3). The 400 W and the
12.3 A are on the 1 ms pulse of Fig. 3 (p.1 note 1), not 8/20 µs.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | C | passive | - | 0 to 20 V working; 32.4 V max clamping voltage | cathode, to the protected rail. VRWM 20 V, leakage 5 µA there; VBR 22.2 V min / 25.5 V max at 1 mA; VC 32.4 V max at IPP 12.3 A; whatever is on the rail must stand 32.4 V in a surge | p.1; table p.3 |
| 2 | A | passive | - | 0 V | anode, to ground. Forward surge 60 A, 8.3 ms half sine | p.1 |

Junction and storage -55 to 150 C (p.1).
