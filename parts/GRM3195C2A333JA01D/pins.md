# GRM3195C2A333JA01D — 33 nF 100 V C0G ceramic capacitor, 1206, 5 % (Murata GRM)

- datasheet: datasheet.pdf — Murata reference sheet GRM3195C2A333JA01-01A, specifications as of Nov. 1, 2021
- package: 1206 (3216M), 3.2 x 1.6 x 0.85 mm (p.1); filed footprint C1206
- supply pin: none (passive)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against p.1 (Rated Value), p.2 and p.4
(Specifications and Test Methods) and p.11 (caution 4).

Rated voltage is "the maximum voltage which may be applied continuously"; with AC on DC, the
peak stays inside it (p.2 item 1). ESR and ripple current: not stated. Self-heating: the surface
must stay inside the operating temperature including the rise (p.11 caution 4); the "below 20°C"
rise limit on that page is headed "Applicable to Rated Voltage of less than 100VDC", which this
100 V part is not. D is the 180 mm reel of 4000.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 100 V rated | 33000 pF +-5 % at 1 kHz, 1.0 Vrms; C0G, 0 +-30 ppm/C from 25 to 125 C; -55 to 125 C; Q 1000 min at 1 kHz; insulation over 10000 Mohm at rated voltage, 1 min; voltage proof 300 % of rated for 1 to 5 s; drift within +-0.2 % | p.1 Rated Value; p.2 items 1, 4-8 |
| 2 | 2 | passive | - | 100 V rated | the other terminal; not polarised | p.1 |
