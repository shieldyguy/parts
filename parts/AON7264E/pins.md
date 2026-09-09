# AON7264E — 60 V N-channel AlphaSGT MOSFET, DFN-8 (3x3, exposed pad)

- datasheet: datasheet.pdf — Alpha & Omega Semiconductor AON7264E Rev.2.0, April 2017
- package: DFN-8 (3x3, exposed pad)
- supply pin: none
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 4 | G | analog_in | in | ±20 V abs max | Vgs; Vgs(th) 1.4-2.4 V (typ 1.8 V) at Id=250 uA, Vds=Vgs; gate resistance Rg 0.6-2.0 ohm (typ 1.2) at f=1MHz; Qg 7 typ/13 max nC at Vgs=4.5V, 14.5 typ/25 max nC at Vgs=10V (Vds=30V, Id=17A) | abs max ratings p.1, electrical characteristics p.2 |
| 5-8,9 | D | passive | - | 60 V abs max | Vds; pins 5-8 plus the exposed pad (pin 9, EP) are all drain; EP is not separately numbered in the datasheet's own package pinout diagram (p.1) but the filed footprint/symbol break it out as pin 9 — see numbering note below; Vds spike (VSPIKE) 72 V max at 10 us pulse, duty <=5%, TJ(MAX)=125C (note I); Id 28 A cont. at Tc=25C, 25 A at Tc=100C (note G, package-limited); IDM 80 A pulsed; avalanche IAS 17 A, EAS 43 mJ (L=0.3mH, note C); Pd 27.5 W at Tc=25C / 11 W at Tc=100C (junction-to-case basis, note B); PDSM 5.0 W at Ta=25C / 3.2 W at Ta=70C (junction-to-ambient basis, board-mounted, note A: 1 in^2 FR-4, 2oz copper, still air, TA=25C); Rds(on) 7.7 typ/9.5 max mOhm at Vgs=10V,Id=17A,Tj=25C, 12.5 typ/15.5 max mOhm at Vgs=10V,Id=17A,Tj=125C, 10.3 typ/13.3 max mOhm at Vgs=4.5V,Id=15A,Tj=25C; Ciss 1100 pF typ, Coss 300 pF typ, Crss 28 pF typ (Vgs=0,Vds=30V,f=1MHz); BVdss 60 V min at Id=250uA,Vgs=0 | abs max ratings p.1, thermal characteristics p.1, electrical characteristics p.2 |
| 1-3 | S | passive | - | - | source, reference; body-diode continuous current IS 28 A max (note G); body-diode Vsd 0.72 typ/1.0 max V at Is=1A,Vgs=0V; reverse recovery trr 19 ns typ, Qrr 65 nC typ at IF=17A, di/dt=500A/us | pinout p.1, electrical characteristics p.2 |

Pin numbering: symbol (part.json) has 1-3=S, 4=G, 5-8=D, 9=D, matching the datasheet's top-view pin diagram (p.1: S on 1,2,3; G on 4; D on 8,7,6,5) exactly for pins 1-8. Pin 9 is the large center footprint pad (9.4x8.3, vs. 1.6x3.1 for the lead pads — confirmed against part.json footprint pads) — the exposed/thermal pad. The datasheet's package top view calls out only pins 1-8 and never numbers the pad; the filed symbol/footprint number it pin 9 and name it D, which is standard construction for this AOS DFN-3x3-EP drain-pad family (matches the sibling part AON7534 in this library, whose datasheet and footprint text also identify the EP as drain, though that part's filed symbol happens not to expose a 9th pin at all). No numbering disagreement on pins 1-8; pin 9 is additional, not conflicting, and carries no independent datasheet citation for its number — only for its identity as drain.
