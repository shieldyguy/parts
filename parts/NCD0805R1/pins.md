# NCD0805R1 — NationStar red LED, 0805

- datasheet: datasheet.pdf — Foshan NationStar chip LED sheet, form FGH/BD-0053.01-21B (no revision printed)
- package: 0805 (2.0 x 1.25 mm)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. The outline is a drawing only; pin 1 cathode follows the filed symbol and the footprint's + mark at pad 2, as on the NCD0603Y2 sheet. JLC lists VF 1.6 to 2.6 V; the datasheet's minimum is 1.5 V.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | - | passive | - | 5 V abs max reverse | cathode; VR; IF 25 mA DC, IFP 50 mA (1/10 duty, 0.1 ms), PD 65 mW, Topr -30 to 85 C; VF 1.5 to 2.6 V | Abs. Max. Ratings p.1 |
| 2 | + | passive | - | - | anode | Outline p.2 |
