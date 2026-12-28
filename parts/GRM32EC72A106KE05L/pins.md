# GRM32EC72A106KE05L — 10 uF 100 V X7S ceramic capacitor, 1210, 10 %

- datasheet: datasheet.pdf — Murata reference sheet GRM32EC72A106KE05-01A (33 pages, Murata's own copy)
- package: 1210 (3225), 3.2 x 2.5 x 2.5 mm (p.1); filed footprint C1210
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet and from the maker's product page, 2026-12-21.

Rated values (sheet p.1 and the specification table): 10 uF +-10 % at 1 kHz, 1.0 Vrms; 100 Vdc;
X7S, +-22 % over -55 to 125 C; dissipation factor 0.1 max; insulation more than 50 ohm.F
(5 Mohm at 10 uF).

The sheet has no bias, ripple or impedance curve. These are read from the charts on the
maker's product page for GRM32EC72A106KE05# (pim.murata.com, read 2026-12-21, 25 C; typical
curves, not guaranteed):

| Condition | Value |
|-----------|-------|
| DC bias 5 V | -4 % |
| DC bias 9 V | -12 % |
| DC bias 10 V | -14 % |
| DC bias 18 V | -33 % |
| DC bias 20 V | -38 % |
| DC bias 26 V | -49 % |
| DC bias 36 V | -63 % |
| DC bias 50 V | -75 % |
| AC 0.5 Vrms against 1 Vrms, no bias | -2 % |
| AC 2 Vrms against 1 Vrms, no bias | +4 % |
| -55 C / -10 C / 80 C / 125 C against 25 C, no bias | -13 % / -2 % / -7 % / -17 % |
| Series resistance 100 / 150 / 200 kHz, no bias | 3.0 / 2.4 / 2.1 mohm |
| Series resistance 1 MHz / 2.4 MHz | 1.8 / 5.4 mohm |
| Self-resonance, no bias | 1.7 MHz (0.9 nH) |
| Self-heating at 3 A rms | 7 to 12 C rise (three curves; the page names no frequency for them) |
| Self-heating at 5 A rms | 20 to 35 C rise |

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 100 V rated | 10 uF +-10 %; X7S; not polarised | sheet p.1 |
| 2 | 2 | passive | - | 100 V rated | the other terminal | sheet p.1 |
