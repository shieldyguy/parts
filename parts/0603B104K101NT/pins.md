# 0603B104K101NT — 100 nF 10 % 100 V X7R MLCC, 0603 (Fenghua)

- datasheet: datasheet.pdf — Fenghua General Type MLCC (general series multilayer ceramic capacitors) specification, 27 printed pages (PDF 30)
- package: 0603, 1.6 x 0.8 x 0.8 mm (PDF p.5); filed footprint C0603
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against PDF p.4 (part code), p.5
(dimensions, temperature characteristics), p.10 (0603 capacitance and voltage chart) and p.16 to
p.19 (test limits). Page numbers here are the PDF's. C88219.

Part code (p.4): 0603, B = X7R, 104 = 100 nF, K = +-10 %, 101 = 100 V, N = nickel barrier,
T = 7 inch reel. The Class II capacitance chart for 0603 (p.10) has voltage columns from 6.3 V
to 50 V only, so the 100 V part is ordered by the code and is not in the sheet's own chart. No
DC-bias curve, ESR, ripple current or self-heating figure is given anywhere in the sheet.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | -100 to 100 V | 100 nF +-10 % at 1 kHz, 1 Vrms; X7R, +-15 % over -55 to 125 C; insulation resistance times capacitance over 100 s (over 25 nF); withstand 250 % of rated voltage for 1 to 5 s; capacitance under DC bias not stated | p.4; p.5; p.16; p.17 |
| 2 | 2 | passive | - | - | the other terminal; no polarity | p.4 |
