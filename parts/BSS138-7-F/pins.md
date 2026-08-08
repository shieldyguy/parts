# BSS138-7-F — 50 V N-channel enhancement mode MOSFET (SOT-23)

- datasheet: datasheet.pdf — Diodes Inc. DS30144 Rev. 25-2, revised June 2024
- package: SOT-23 (Standard), 3-pin
- extracted: 2026-08-04

Pinout note: the datasheet's Top View / Equivalent Circuit diagrams (p.1)
show D on the single-lead side and G, S on the two-lead side (G left, S
right) but do not print numeric pin labels. Pin numbers below follow the
standard JEDEC SOT-23 convention (pin 1 = bottom-left, pin 2 = bottom-right,
pin 3 = single lead on the opposite edge) mapped onto that G/S/D layout —
this is the near-universal pinout used for BSS138 across vendors (Diodes,
onsemi, Nexperia all agree), but it is **inferred from lead position, not
printed as numbers on this datasheet.**

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | Gate | logic_in | in | VGS = ±20 V abs max continuous (±40 V non-repetitive, pulse width < 50 µs); VGS(th) = 0.5-1.5 V (1.2 V typ) | high-impedance input; pin number inferred from lead position | p.1 Top View/Equivalent Circuit; §Maximum Ratings / §Electrical Characteristics p.2 |
| 2 | Source | passive | - | reference terminal for VGS/VDS; body diode VSD forward, ~0.4-0.7 V typ (Fig. 9) | RDS(on) (S-D) = 3.5 Ω max (1.4 Ω typ) @ VGS = 10 V, ID = 0.22 A | p.1 Top View; §Electrical Characteristics p.2, Fig. 9 p.4 |
| 3 | Drain | passive | - | VDSS = 50 V abs max; VDGR = 50 V abs max (RGS ≤ 20 kΩ); BVDSS = 50 V min @ VGS = 0, ID = 250 µA | RDS(on) (D-S) = 3.5 Ω max (1.4 Ω typ) @ VGS = 10 V, ID = 0.22 A; ID = 200 mA cont. / IDM = 1 A pulsed | §Maximum Ratings / §Electrical Characteristics p.2 |
