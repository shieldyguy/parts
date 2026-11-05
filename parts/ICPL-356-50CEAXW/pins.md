# ICPL-356-50CEAXW — Isomicron phototransistor optocoupler, 80 V VCEO, 3750 Vrms, half-pitch SOP-4

- datasheet: datasheet.pdf — Isomicron ICPL-356, Rev V01, 2023/07/23
- package: SOP-4 (SM-SL lead form, option 5)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. The "C" in the MPN reads as CTR rank C, 200 to 400 % at IF 5 mA, VCE 5 V (order code ICPL-356-5 0 X E: lead form 5, performance 0, rank X, E halogen-free). The LED side and the transistor side are isolated (3750 Vrms, 1 min); their limits are relative to their own pins.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | AN | passive | in | - | LED anode; IF 60 mA abs max, IFP 1 A (100 us, 100 Hz); VF 1.24 typ / 1.4 V max at 10 mA; PI 100 mW | Pin Configuration p.3; Abs. Max. Ratings p.3; Electrical Optical Characteristics p.4 |
| 2 | CA | passive | - | 6 V abs max reverse | LED cathode; VR 6 V across the LED, IR 10 uA max at 6 V | Pin Configuration p.3; Abs. Max. Ratings p.3 |
| 3 | EM | passive | - | 7 V abs max reverse | phototransistor emitter; VECO 7 V | Pin Configuration p.3; Abs. Max. Ratings p.3 |
| 4 | COL | passive | - | 80 V abs max | phototransistor collector, VCEO 80 V; IC 50 mA; PO 150 mW, PTOT 200 mW; VCE(sat) 0.2 V max at IF 20 mA, IC 1 mA | Pin Configuration p.3; Abs. Max. Ratings p.3; Electrical Optical Characteristics p.4 |
