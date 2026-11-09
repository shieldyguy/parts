# KT-0805Y — Kento yellow LED, 0805

- datasheet: datasheet.pdf — Kento KT-0805Y, Rev KT-0A (no date printed)
- package: 0805 (2.0 x 1.2 mm)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. The datasheet is titled KT-0805Y (yellow), which is this part. JLC lists 40 mW and VF 1.8 to 2.4 V; the datasheet prints no power rating and VF 2.0 to 2.2 V. The datasheet's outline numbers no pads; pin 1 anode follows the filed symbol and the footprint's + mark at pad 1.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | + | passive | - | - | anode | Outline p.1 |
| 2 | - | passive | - | 5 V abs max reverse | cathode; VR; IF 20 mA DC, IFP 100 mA, Topr -40 to 85 C, no power rating printed; VF 2.0 to 2.2 V | Abs. Max. Ratings p.2 |
