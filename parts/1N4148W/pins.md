# 1N4148W — 100 V silicon epitaxial planar switching diode, SOD-123

- datasheet: datasheet.pdf — Semtech Electronics Ltd, Rev 05, dated 20/09/2016
- package: SOD-123F_L2.7-W1.6-LS3.8-RD, the filed JLC footprint for the datasheet's
  2-lead SOD-123 package outline (p.3: D 2.6-2.7, E 1.55-1.65, HE 3.55-3.85 mm),
  marking "W1"
- supply pin: none (passive, no supply pin)
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

Pin numbering agrees between symbol and datasheet: part.json's filed symbol
gives pin 1 = K (cathode), pin 2 = A (anode); the datasheet's own PINNING
table (p.1) independently gives pin 1 = Cathode, pin 2 = Anode, matching
the "1 O—CATHODE ▷|—ANODE—O 2" simplified outline/symbol drawing on the
same page. No disagreement to flag.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 100 V abs max reverse | VRM 100 V, VR (working, continuous) 75 V; V(BR)R 75 V min at IR = 1 µA; peak reverse leakage IR 1 µA max at VR = 75 V (25 nA max at VR = 20 V; 50 µA max at VR = 75 V, Tj = 150°C; 30 µA max at VR = 25 V, Tj = 150°C); total capacitance CT 2 pF max at VR = 0 V, f = 1 MHz; reverse recovery trr 4 ns max at IF = 10 mA, Irr = 1 mA, VR = 6 V, RL = 100 Ω | Abs. Max. Ratings & Characteristics tables p.1 |
| 2 | A | passive | - | - | anode; IF(AV) 150 mA rated average rectified forward current; IFSM non-repetitive surge 4 A (1 µs), 1 A (1 ms), 0.5 A (1 s); VF max 0.715 V at IF = 1 mA, 0.855 V at 10 mA, 1 V at 50 mA, 1.25 V at 150 mA; Ptot 400 mW, RθJA 312°C/W, Tj 150°C max, Tstg -65 to +150°C | Abs. Max. Ratings & Characteristics tables p.1 |
