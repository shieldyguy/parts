# XL-1608UBC-04 — XINGLIGHT blue 0603 LED

- datasheet: datasheet.pdf — XINGLIGHT XL-1608UBC-04 technical data sheet; no revision letter/date
  printed in the document body, PDF metadata creation date 2025-09-02 (WPS). Downloaded from the
  LCSC product page for C965807.
- package: 0603 (1.6 x 0.8 x 0.4 mm), matches part.json package LED0603-RD_BLUE
- supply pin: none
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

Polarity: outline-dimension page's polarity diagram (p.7) shows pin ② as anode (+) and pin ① as
cathode (−); both top-view package drawings on the same page mark pin 1 next to the green
cathode-band mark. Matches the filed symbol (part.json: 1 K, 2 A) exactly — no disagreement.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 5 V abs max reverse | VR 5 V max; IR ≤1 µA at VR=5V; IF 20 mA max continuous, IFP 80 mA max peak (pulse width ≤0.1 ms, duty ≤1/10); PD 70 mW max; Vf 2.7 V min / 3.4 V max at IF=20mA (no typ value given); Iv 120-270 mcd at IF=20mA; λd 460-475 nm, λp 465 nm typ at IF=20mA | Absolute Maximum Rating table and Optical-electrical parameter table, p.3 |
| 2 | A | passive | - | - | anode | Outline Dimension polarity diagram, p.7 |
