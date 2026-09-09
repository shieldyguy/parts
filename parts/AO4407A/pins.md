# AO4407A — UMW/Youtai 30 V -14 A P-channel MOSFET, SOP-8 (second-source of AOS AO4407A)

- datasheet: datasheet.pdf — UMW/UTD Semiconductor AO4407A, Nov.2024 (no letter revision printed)
- package: SOP-8
- supply pin: none
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 4 | G | analog_in | in | ±25 V abs max | Vgs(th) -1.3 to -2.3 V (-1.8 V typ) at Vds=Vgs, Id=-250 µA; Igss ±100 nA max at Vds=0, Vgs=±25 V | §4 p.1 (abs max), §6 p.3 (electrical) |
| 1,2,3 | S | passive | - | - | source; body diode Vsd -0.7 V typ / -1 V max at Is=-1A, Vgs=0; max continuous body-diode current Is=-4 A | §6 p.3 |
| 5,6,7,8 | D | passive | - | -30 V abs max (Vds) | continuous Id -14 A at Ta=25°C, -11 A at Ta=70°C (IDM -56 A pulsed); Rds(on) 9.5 mΩ typ/11.5 mΩ max at Vgs=-10V, Id=-14A; 14.7 mΩ typ/18.5 mΩ max at Vgs=-4.5V, Id=-10A; Bvdss -30 V min at Id=-250µA, Vgs=0; Idss -1 µA max (-5 µA at Tj=55°C) at Vds=-30V, Vgs=0; Pd 3.1 W at Ta=25°C, 2.0 W at Ta=70°C | §4 p.1 (abs max), §6 p.3 (electrical) |
