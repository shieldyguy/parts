# BCM857BS-7-F — Diodes matched dual PNP, 45 V, SOT-363

- datasheet: datasheet.pdf — Diodes DS37299 Rev. 2 - 2, June 2023
- package: SOT-363. "Top View Pin-Out" (p.1): 1 E1, 2 B1, 3 C2 along the bottom, 4 E2, 5 B2, 6 C1 along the top. Checked against part.json pin by pin: no disagreement. Q1 = E1/B1/C1 (pins 1/2/6), Q2 = E2/B2/C2 (pins 4/5/3).
- supply pin: none
- extracted: 2026-11-26

Drafted by Claude from the datasheet, 2026-11-26; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | E1 | passive | - | 45 V abs max E-to-C, 5 V abs max reverse E-to-B | Q1 emitter | abs max p.2 |
| 2 | B1 | analog_in | in | 5 V abs max reverse E-B; peak base current 200 mA | Q1 base. Matched to Q2: VBE1-VBE2 2 mV max (no typical given) and hFE1/hFE2 0.9 min, 1 typ, both at VCE = -5 V, IC = -2 mA; that is the only current the matching is given at. VBE(on) -580/-665/-750 mV min/typ/max at the same point | abs max p.2; elec char p.2 |
| 3 | C2 | passive | - | 45 V abs max (VCEO), 50 V (VCBO); 100 mA continuous, 200 mA peak | Q2 collector; hFE 220 to 475 at VCE = -5 V, IC = -2 mA; ICBO 15 nA max at VCB = -30 V; 200 mW total for the device (both transistors) | abs max p.2; thermal p.2; elec char p.2 |
| 4 | E2 | passive | - | as pin 1 | Q2 emitter | abs max p.2 |
| 5 | B2 | analog_in | in | as pin 2 | Q2 base | abs max p.2; elec char p.2 |
| 6 | C1 | passive | - | as pin 3 | Q1 collector | abs max p.2; elec char p.2 |
