# DMMT3906W-7-F — Diodes matched dual PNP, SOT-363

- datasheet: datasheet.pdf — Diodes DS30312 Rev. 13-2, February 2018
- package: SOT-363. Datasheet's "Device Schematic and Pin-Out, Top View" (p.1) marks pin 1 with a
  dot at B2 (bottom-left); numbering runs 1-2-3 bottom left-to-right (B2, B1, C1) and 4-5-6 top
  right-to-left (E1, E2, C2). Checked against part.json pin by pin: 1 B2, 2 B1, 3 C1, 4 E1, 5 E2,
  6 C2 — matches exactly, no disagreement. Unit split (part.json `units`): Q1 = B1/C1/E1 (pins
  2/3/4), Q2 = B2/C2/E2 (pins 1/6/5).
- supply pin: none
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B2 | analog_in | in | 5 V abs max reverse E-B | VEBO -5.0 V abs max (Q2 base); BVEBO -5.0 V min. Board runs the pair 1 uA-1 mA; datasheet's lowest characterised IC is -100 uA (ON characteristics table and Fig.3 x-axis floor) — a decade above the board's 1 uA floor, so behavior there is extrapolated, not measured | abs max p.2, elec char p.3, Fig.3 p.4 |
| 2 | B1 | analog_in | in | 5 V abs max reverse E-B | VEBO -5.0 V abs max (Q1 base); BVEBO -5.0 V min. VBE matching vs Q2: VBE1-VBE2 1 mV typ / 2 mV max at IC=-2mA, VCE=-5V. hFE matching: hFE1/hFE2 1% typ / 2% max, same conditions | abs max p.2, matching char p.3 |
| 3 | C1 | passive | - | 40 V abs max, 200 mA continuous | VCEO/VCBO -40 V abs max; IC -200 mA abs max; PD 200 mW total device (both transistors); Q1 collector | abs max p.2 |
| 4 | E1 | passive | - | 40 V abs max E-to-C, 5 V abs max reverse E-to-B | VCEO -40 V abs max; VEBO -5.0 V abs max; Q1 emitter | abs max p.2 |
| 5 | E2 | passive | - | 40 V abs max E-to-C, 5 V abs max reverse E-to-B | VCEO -40 V abs max; VEBO -5.0 V abs max; Q2 emitter | abs max p.2 |
| 6 | C2 | passive | - | 40 V abs max, 200 mA continuous | VCEO/VCBO -40 V abs max; IC -200 mA abs max; PD 200 mW total device (both transistors); Q2 collector | abs max p.2 |
