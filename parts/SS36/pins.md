# SS36 — HJC 60 V 3 A Schottky rectifier, SMA

- datasheet: datasheet.pdf — HJC (Zhuhai Hongjiacheng) SS32 thru SS320, Rev 2.0
- package: SMA (DO-214AC)
- supply pin: none
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A | passive | - | - | anode. **Filed symbol numbers pin 1 = A, pin 2 = K** — the opposite of SS34's filed symbol (pin 1 = K, pin 2 = A) in this same library. Datasheet itself never numbers the two SMA terminals (two-terminal part, ID'd only by the cathode band), so this is not a symbol-vs-datasheet conflict but a numbering mismatch between two filed parts in the same footprint family. Do not assume pin 1 = K when swapping SS34 <-> SS36 on a board. | symbol pins, part.json; package outline p.3 |
| 2 | K | passive | - | 60 V abs max reverse | VRRM = VDC = 60 V (Maximum Ratings, p.1). IF(AV) 3.0 A avg (60 Hz sine, resistive load); IFSM 80 A (8.3 ms half-sine surge), both p.1. VF 0.70 V max at IF = 3 A (SS35/SS36 column, Electrical Characteristics, p.2). IR 0.5 mA at VR = VDC = 60 V, TA = 25 °C; 50 mA at VR = VDC, TA = 100 °C (SS32-SS36 column, Electrical Characteristics, p.2). Cathode identified by the cathode band on the package outline, p.3. | Maximum Ratings p.1; Electrical Characteristics p.2; package outline p.3 |
