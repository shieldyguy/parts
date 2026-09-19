# SMBJ26A — 600 W unidirectional TVS, 26 V stand-off, 42.1 V clamp (DO-214AA/SMB)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) SMBJ Series, Rev 1.1 (LCSC copy dated 2023-12-28)
- package: DO-214AA (SMB), 2-terminal
- extracted: 2026-09-09
- repaired: 2026-09-15 — the clamping voltage now leads both limit cells

Drafted by Claude from the datasheet, 2026-09-09; repaired 2026-09-15; Chris to ratify.

Pin 1 is the cathode. The datasheet numbers neither terminal: the package outline (p.2,
Package Outline Dimensions) marks a physical "Cathode Band (For uni-directional products
only)" on one end and stops there. The filed symbol (part.json, LCSC C19077580) numbers
pin 1 = K and pin 2 = A, and no numeric scheme in the datasheet competes with it — so
pin 1 = cathode rests on the symbol plus the band, not on a numbered datasheet pinout.
These rows assume the normal orientation: cathode on the protected rail, anode to ground.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 42.1 V max clamping voltage; 26 V stand-off; 28.90-31.90 V breakdown at 1 mA | VC 42.1 V at IPP 14.25 A (10/1000 us, non-repetitive, derated above Ta 25 C per Fig. 2); VRWM 26 V; VBR 28.90 V min / 31.90 V max at IT 1 mA; IR 5 uA max at VRWM; PPPM 600 W, PM(AV) 5.0 W at TL 75 C | p.2 Electrical Characteristics, SMBJ26A row; p.1 Maximum Ratings (PPPM, PM(AV)) |
| 2 | A | passive | - | 42.1 V max clamping voltage across the part; 26 V stand-off; 28.90-31.90 V breakdown at 1 mA | the return terminal — the 42.1 V stands cathode-to-anode. Forward direction, anode positive: VF 3.5 V max at IF 25 A, unidirectional only (Note 4, VBR under 200 V); IFSM 100 A for one 8.3 ms half sine, 4 pulses per minute max (Note 3) | p.2 Electrical Characteristics, SMBJ26A row; p.1 Maximum Ratings and Notes (3)(4) |

Junction and storage temperature -55 to +150 C; RthJ-L 20 C/W, RthJ-A 100 C/W (p.1,
Maximum Ratings). These sat in a `*` row until 2026-09-15 — a temperature in the
Swing / Limit column resolves as volts, and with both terminals listed nothing could
ever reach that row.

42.1 V is the maximum across the part at the full rated 14.25 A pulse, so a surge leaves
the protected rail at 42.1 V, not at 26 V. Everything on that rail has to survive 42.1 V.
A 30 V or 40 V part behind this TVS is not protected by it — which part to fit is a
selection question this TVS does not answer.

A note here until 2026-09-15 said a downstream buck was rated 40 V abs max and that the
clamp cleared it by 2.1 V. It named no buck. On the CleanPAP test board the part on this
rail is an LMR16030SDDAR, 65 V abs max; the claim is removed rather than carried.
