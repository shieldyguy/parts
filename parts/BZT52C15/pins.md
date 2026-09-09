# BZT52C15 — 15 V zener diode, SOD-123

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng Technology (HJC) Rev 2.1, "BZT52C2V0 THRU
  BZT52C75" series datasheet
- package: SOD-123. The datasheet's package drawing (p.4) marks only "Cathode Band" on the
  outline — it does not number the two leads, since a 2-terminal part has no pin-numbered
  diagram to check against. The filed symbol (part.json: pin 1 = K, pin 2 = A) follows the
  same band = cathode convention as the datasheet and as every other filed SOD-123 diode
  (B5819W_SL, FC-1608G1-520); footprint pad 1 carries the polarity-dot silk marker on the
  same side as symbol pin 1, so symbol and footprint agree. No independent numbered source
  to catch a disagreement against, so this is convention-matched, not datasheet-confirmed.
- supply pin: none
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 14.25 to 15.75 V | cathode — in this design, sits on the 12-24 V rail (P-channel FET source), clamping the gate-source. Vz min/nom/max 14.25/15/15.75 V at Izt=5 mA (row BZT52C15, marking WJ); Zzt=30 ohm at Izt=5mA; Zzk=200 ohm at Izk=1.0 mA; Pd=350 mW; Tj/Tstg -55 to +150 C; RθJ-A=357 C/W; tempco 9.2 to 13.0 mV/C | Electrical Characteristics table p.2 (BZT52C15/WJ row); Maximum Ratings table p.1 |
| 2 | A | passive | - | 0.9 V forward drop at If=10mA | anode — in this design, ties to the gate node pulled to ground through 100k. Reverse leakage IR=0.1 uA at VR=10.5 V (row BZT52C15) | Maximum Ratings table p.1 (VF); Electrical Characteristics table p.2 (IR@VR, BZT52C15/WJ row) |
