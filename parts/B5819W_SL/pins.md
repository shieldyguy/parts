# B5819W SL — Jiangsu Changjiang 40 V 1 A Schottky, SOD-123

- datasheet: datasheet.pdf — JSCJ B5817W-5819W, LCSC copy C8598 (undated; sheet has no revision, the LCSC file id is LCSC2304140030)
- package: SOD-123. Pin 1 = cathode (marking bar end), pin 2 = anode, as the filed symbol
  (part.json: 1 '-', 2 '+').
- supply pin: none
- extracted: 2026-08-30

Drafted by Claude from the datasheet, 2026-08-30; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 40 V abs max reverse | VRRM = VRWM = VDC 40 V, VR(RMS) 28 V; 1 A average forward, 9 A surge (8.3 ms); Vf 0.6 V max at 1 A, 0.9 V at 3 A; Ir 1 mA max at 40 V; Cd 120 pF; Pd 500 mW, Tj 125 C | ratings table p.1 |
| 2 | A | passive | - | - | anode | ratings table p.1 |
