# LTV-217-B-G — Lite-On phototransistor optocoupler, 70 V VCEO, CTR rank B, half-pitch SOP-4

- datasheet: datasheet.pdf — Lite-On LTV-217-G, DS70-2009-0016, Rev A, effective 09/06/2012
- package: SOP-4 half pitch (1.27 mm)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pages cited are the sheet's printed "Page n of 11" (PDF page n+1; the cover is unnumbered); the footer prints "Rev.-, July 16, 2012", the cover "Revision: A". CTR rank B is 130 to 260 % at IF 5 mA, VCE 5 V. The sheet contradicts itself on isolation: Features says 3.75 kVrms, the Absolute Maximum Rating table says Viso 3000 Vrms; design to 3000. The LED side and the transistor side are isolated; their limits are relative to their own pins.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | AN | passive | in | - | LED anode; IF 50 mA abs max; VF 1.2 typ / 1.4 V max at 20 mA; P 70 mW | Outline Dimensions p.2; Abs. Max. Rating p.4; Electrical-Optical Characteristics p.5 |
| 2 | CAT | passive | - | 6 V abs max reverse | LED cathode; VR 6 V across the LED; IR 10 uA max at 4 V | Outline Dimensions p.2; Abs. Max. Rating p.4 |
| 3 | EM | passive | - | 7 V abs max reverse | phototransistor emitter; VECO 7 V | Outline Dimensions p.2; Abs. Max. Rating p.4 |
| 4 | COL | passive | - | 70 V abs max | phototransistor collector, VCEO 70 V; IC 50 mA; PC 150 mW, Ptot 200 mW; VCE(sat) 0.4 V max at IF 8 mA, IC 2.4 mA | Outline Dimensions p.2; Abs. Max. Rating p.4; Electrical-Optical Characteristics p.5; CTR Rank Table p.6 |
