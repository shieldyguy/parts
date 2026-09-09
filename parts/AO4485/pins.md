# AO4485 — Alpha & Omega Semiconductor 40 V P-channel MOSFET, SOIC-8

- datasheet: datasheet.pdf — Alpha & Omega Semiconductor AO4485, Rev1 Nov. 2010
- package: SOIC-8
- supply pin: none
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 4 | G | analog_in | in | ±20 V abs max | Vgs(th) -1.7 to -2.5 V (-1.9 V typ) at Vds=Vgs, Id=-250 µA; Igss ±100 nA max at Vds=0, Vgs=±20 V | Abs Max Ratings table p.1 (Vgs); Electrical Characteristics table p.2 (Vgs(th), Igss) |
| 1,2,3 | S | passive | - | - | source; body diode Vsd -0.7 V typ / -1 V max at Is=-1A, Vgs=0; max continuous body-diode current Is=-3 A; body diode reverse recovery trr 38 ns typ/49 ns max, Qrr 47 nC typ at If=-10A, dI/dt=100A/µs | Electrical Characteristics table p.2 |
| 5,6,7,8 | D | passive | - | -40 V abs max | Vds -40 V (10 s and steady state, same rating); continuous Id -12 A (10 s) / -10 A (steady state) at Ta=25°C, -9 A (10 s) / -8 A (steady state) at Ta=70°C; pulsed Idm -120 A; avalanche Iar -28 A, Ear 118 mJ at L=0.3 mH; Bvdss -40 V min at Id=-250 µA, Vgs=0; Idss -1 µA max at Tj=25°C, -5 µA max at Tj=55°C (Vds=-40V, Vgs=0); Rds(on) 12.5 mΩ typ / 15 mΩ max at Vgs=-10V, Id=-10A (19/23 mΩ at Tj=125°C); 16 mΩ typ / 20 mΩ max at Vgs=-4.5V, Id=-8A; Pd 3.1 W (10 s) / 1.7 W (steady state) at Ta=25°C, 2.0 W (10 s) / 1.1 W (steady state) at Ta=70°C — steady-state basis is RθJA 59°C/W typ / 75°C/W max, 10 s basis is RθJA 31°C/W typ / 40°C/W max, RθJL (junction-to-lead, steady state) 16°C/W typ / 24°C/W max; RθJA measured with the device mounted on 1 in² FR-4 board, 2 oz copper, still air, Ta=25°C (footnote A) | Abs Max Ratings + Thermal Characteristics tables p.1; Electrical Characteristics table p.2; footnote A p.2 |
