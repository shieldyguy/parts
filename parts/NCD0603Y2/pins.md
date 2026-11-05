# NCD0603Y2 — NationStar yellow LED, 0603

- datasheet: datasheet.pdf — Foshan NationStar chip LED sheet, form FGH/BD-0053.01-21B (no revision printed)
- package: 0603 (1.6 x 0.8 mm)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. The datasheet numbers pad 1 cathode, pad 2 anode, as the filed symbol does. JLC lists VF 1.6 to 2.6 V; the datasheet's minimum is 1.5 V.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 5 V abs max reverse | cathode; VR; IF 25 mA DC, IFP 50 mA (1/10 duty, 0.1 ms), PD 65 mW, Topr -30 to 85 C; VF 1.5 to 2.6 V | Abs. Max. Ratings p.1 |
| 2 | A | passive | - | - | anode | Outline p.2 (pad 1 -, pad 2 +) |
