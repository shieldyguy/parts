# AON7534 — AOS 30 V N-channel MOSFET, DFN 3x3 EP (PQFN-8), low-side switch

- datasheet: datasheet.pdf — AOSMD AON7534 Rev.1.0, April 2016
- package: DFN 3x3 EP (PQFN-8)
- supply pin: none
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 4 | G | analog_in | in | ±20 V abs max | Vgs(th) 1.4-2.2 V (typ 1.8 V) at Id=250 uA; gate resistance Rg 0.7-2.3 ohm typ 1.5 | abs max ratings p.1, electrical characteristics p.2 |
| 5-8 | D | passive | - | 30 V abs max (Vds) | Id 30 A continuous at Tc=25C, 23 A at Tc=100C (package-limited, note G); Pd 23 W at Tc=25C, 9 W at Tc=100C (junction-to-case basis, note B); Rds(on) 4.1 typ/5 max mOhm at Vgs=10V,Id=20A, 6.7 typ/8.5 max mOhm at Vgs=4.5V,Id=20A (Tj=25C); Vds surge to 36 V for t<=100 ns; body diode Vsd 0.7-1 V at Is=1A; pins 5-8 plus the exposed pad (EP) are all drain | abs max ratings p.1, electrical characteristics p.2, thermal p.1 |
| 1-3 | S | passive | - | - | source; body-diode continuous current Is=28 A max | pinout p.1, electrical characteristics p.2 |

Pin numbering: symbol (part.json) has 1-3=S, 4=G, 5-8=D, matching the datasheet's top-view pin diagram (p.1: S on 1,2,3; G on 4; D on 8,7,6,5) exactly. No disagreement.
