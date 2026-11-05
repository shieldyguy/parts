# KT-0805W — Kento white LED, 0805

- datasheet: datasheet.pdf — Shenzhen Kento KT-0805-W, Rev A3, issued 2017.05.16
- package: 0805 (2.0 x 1.25 mm)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. JLC agrees. The outline labels cathode and anode but numbers no pads; pin 1 anode follows the filed symbol and the footprint's + mark at pad 1.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A | passive | - | - | anode | Outline p.2 (cathode/anode drawn) |
| 2 | K | passive | - | 5 V abs max reverse | cathode; VR; IF 25 mA DC, IFP 100 mA (1/10 duty, 0.1 ms), Pd 80 mW, Topr -30 to 85 C; VF 2.6 to 3.2 V at 5 mA | Abs. Max. Ratings p.3 |
