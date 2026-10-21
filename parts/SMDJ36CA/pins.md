# SMDJ36CA — 36 V 3 kW bidirectional TVS, DO-214AB (SMC)

- datasheet: datasheet.pdf — Littelfuse SMDJ Series (LCSC copy, 2304140030)
- package: DO-214AB (SMC), 2-terminal, no polarity
- extracted: 2026-10-08

Drafted by Claude from the datasheet, 2026-10-08; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | - | passive | - | 36 V standoff (reverse stand-off) either way | VBR 40.00 min / 44.20 max at IT 1 mA (the 44.2 V some listings print is the max); VC 58.1 V max at Ipp 51.6 A (10/1000 us); IR 2 uA max at VR | p.2 SMDJ36CA row |
| 2 | - | passive | - | as pin 1 | bidirectional: either pin to either rail | p.2 |

PPPM 3000 W at 10/1000 us, TA 25 C (p.1). VBR moves with junction temperature:
VBR(TJ) = VBR(25 C) x (1 + aT x (TJ - 25)), aT typical 0.1 %/C (p.1 features). At -40 C
the minimum breakdown is 40.00 x 0.935 = 37.4 V. TJ -65 to 150 C. Marking DFP.
