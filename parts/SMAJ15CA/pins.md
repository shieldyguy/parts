# SMAJ15CA — HJC 400 W bidirectional TVS, DO-214AC (SMA)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) SMAJ Series, Rev 1.1 (printed "Rev:1.1")
- package: DO-214AC (SMA). Bidirectional (CA suffix): no anode/cathode. The symmetric
  back-to-back structure makes pins 1 and 2 electrically interchangeable — the filed symbol
  (part.json) leaves both pins unnamed ("1"/"2", electrical_type unspecified), consistent
  with that. The datasheet's package drawing (p.2) prints a "Cathode Band" on the outline,
  but that marking is shared across the whole SMAJ family drawing (uni- and bi-directional)
  and is a pick-and-place/orientation reference only — it has no electrical meaning on the
  CA (bidirectional) variant.
- supply pin: none
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | - | passive | - | 15 V stand-off; clamps to 24.4 V at 16.4 A pulse | bidirectional, pins interchangeable (no anode/cathode); Vrwm 15 V; Vbr 16.7-18.5 V min/max @ It 1 mA; Vc 24.4 V @ Ipp 16.4 A (10/1000 us pulse); Ppk (Pppm) 400 W (10/1000 us); Ir <=1 uA @ Vrwm (note: for bidirectional parts with Vrwm <=10 V the Ir limit doubles, does not apply at 15 V) | Electrical Characteristics table p.2 (SMAJ15CA row); Maximum Ratings table p.1 (Pppm) |
