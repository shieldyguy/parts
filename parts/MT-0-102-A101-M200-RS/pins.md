# MT-0-102-A101-M200-RS — YUEN FUNG SPDT ON-ON toggle, PC pins

- datasheet: datasheet.pdf — YuenFung SM00217ZNR, spec rev A0 2021.7.21, spec sheet published 2023-02-13
- package: through-hole, 3 pins
- supply pin: none
- extracted: 2026-09-09

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 2 | COM | passive | - | 250 VAC max; 5 A max at 125 VAC, 2 A max at 250 VAC | pole — single stub off the pivot dot in the schematic symbol; board's 9 V <100 mA load is far under rating | p.2, p.3 |
| 1 | NO1 | passive | - | 250 VAC max; 5 A max at 125 VAC, 2 A max at 250 VAC | throw contact; made to COM in lever POS.1 (table: POS.1=ON) | p.2 |
| 3 | NO2 | passive | - | 250 VAC max; 5 A max at 125 VAC, 2 A max at 250 VAC | throw contact; made to COM in lever POS.3 (table: POS.3=ON) | p.2 |

A 2-position ON-ON SPDT: the model table (p.2, "手柄位置及导通端子示意图") lists the lever
positions for circuit code 102 as POS.1 = ON, POS.2 = NONE, POS.3 = ON. NONE means this model has
no center position (the lever rests only at POS.1 or POS.3); it is not a center-off. COM is always
made to one throw: no OFF state. Contact resistance is specified at 20 mΩ max, tested
at 100 mA (p.2, p.3 item 2.1) — the board's switching current sits right at that test point, well
inside the 5 A/125 VAC power rating. Contacts are silver-plated copper alloy, not gold — fine at
100 mA, not intended for true dry-circuit/low-level signal switching.
