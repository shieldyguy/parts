# APH0518T1R5M — APV 1.5 uH molded metal-alloy power inductor, 6.64 A Isat, 26 mOhm, 5.4 x 5.2 x 1.6 mm

- datasheet: datasheet.pdf — APV Technologies APH Series, revised 2026-09-17 (LCSC's copy, C5349670)
- package: SMD 5.4 x 5.2 x 1.6 mm (APH0518, p.2); filed footprint IND-SMD_L5.4-W5.2
- supply pin: none
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against pp.1, 2 and 4.

Sources: "p.1" = Features, part numbering; "p.2" = Dimensions and Recommended Land Pattern;
"p.4" = APH0518 electrical table; the Isat/Irms definitions sit under the last table.

The TPS63020's coil at 5 V out, 1 A, from a 2.9-4.3 V cell. The maker's sheet says what the
brief asks for: "Molded SMD Power Inductors", "Metal material for large current and low DCR",
"Closed magnetic circuit design reduces leakage flux" (p.1). 1.5 uH is TI's typical value
(SLVS916I p.13). Isat 6.64 A in the guaranteed column (8.00 typ, at about 30% drop), above the
TPS63020's 4.5 A maximum average switch current limit plus half the ripple (about 4.7 A). Irms
6.74 A (7.50 typ, 40 C rise). Land pattern p.2: I 1.90, J 2.20, H 2.50 mm.

Why not WPN4020H1R5MT (the house WPN series, same value, Isat 7.7 A): Sunlord's sheet calls the
WPN "Wire Wound SMD Power Inductors" with a metal core and a closed magnetic circuit, not a
molded part, and its JLC stock fell to 127 in April 2026 (3,697 today). The APH0518 has held
above 1,000 all year (no low-stock event since February) with 7,584 today.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | - | 1.5 uH +-20% at 100 kHz 1 V; DCR 26 mOhm max; Isat 6.64 A (guaranteed), Irms 6.74 A; -55 to 125 C including self-heating | p.1; p.4 |
| 2 | 2 | passive | - | - | the other end; not polarised | p.4 |
