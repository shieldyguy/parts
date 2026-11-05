# IS281B-N-AXW — ISOMICRON phototransistor optocoupler, 3750 Vrms, CTR 130-260 %, SSOP-4

- datasheet: datasheet.pdf — ISOMICRON IS281X-N, Rev V01, release date 2023/07/27
- package: SSOP-4
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | AN | passive | in | - | LED anode; IF 60 mA abs max, IFP 1 A (100 us, 100 Hz); VF 1.4 V max at 10 mA; PI 100 mW | Pin Configuration p.3; Abs. Max. Ratings p.3; Elec. Opt. Char. p.4 |
| 2 | CAT | passive | in | 6 V abs max reverse | LED cathode; VR 6 V; IR 10 uA max at 6 V | Pin Configuration p.3; Abs. Max. Ratings p.3; Elec. Opt. Char. p.4 |
| 3 | EM | passive | - | 7 V abs max reverse | phototransistor emitter; VECO 7 V | Pin Configuration p.3; Abs. Max. Ratings p.3 |
| 4 | COL | passive | out | 80 V abs max | phototransistor collector; VCEO 80 V, IC 50 mA, PO 150 mW, Ptot 200 mW; CTR 130-260 % at IF 5 mA, VCE 5 V (B rank); VCE(sat) 0.2 V max at IF 10 mA, IC 1 mA; isolation 3750 Vrms | Pin Configuration p.3; Abs. Max. Ratings p.3; Elec. Opt. Char. p.4 |
