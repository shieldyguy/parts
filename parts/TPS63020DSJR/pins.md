# TPS63020DSJR — TI 4 A-switch synchronous buck-boost, 1.8-5.5 V in, adjustable 1.2-5.5 V out, 2.4 MHz, VSON-14 3x4

- datasheet: datasheet.pdf — TI SLVS916I, July 2010, revised October 2019 (ti.com)
- package: VSON-14 (DSJ) 3 x 4 mm, 0.5 mm pitch, PowerPAD; filed footprint
  VSON-14_L4.0-W3.0-P0.50-BL-EP_TI_DSJ, the PowerPAD numbered 15 (PGND)
- supply pin: 10 (VIN), 1 (VINA)
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against pp.4, 5, 6, 13-15.

Sources: "p.4" = Pin Functions; "p.5" = Absolute Maximum Ratings, ESD, Recommended Operating
Conditions, Thermal; "p.6" = Electrical Characteristics; "p.13" = 8.2 Typical Application and
Table 1 (L/C matrix); "p.14-15" = inductor and capacitor selection.

PS/SYNC is the pin that forces fixed-frequency operation: high = PWM at 2.4 MHz always (power
save off), low = power save at light load, a 2.2-2.6 MHz clock = synchronised. It must not float.

Design numbers (p.13-15): L = 1.5 uH is TI's typical application (Table 1 note 3, with 3 x 22 uF
out); 1.0 uH or 1.5 uH for 1.5-2 A loads, 2.2 uH allowed at lower load; never below 1 uH.
Saturation current to clear: the average switch current limit, 4.5 A max, plus half the ripple
(about 0.17 A at 2.9 V in, 5 V out, 1.5 uH). TI's own picks are 5.1 and 5.4 A Isat (Table 2).
The house coil is APH0518T1R5M (1.5 uH, 6.64 A Isat guaranteed). At 5 V out from a 2.9-4.3 V
cell the part is always boosting; IPEAK at 1 A out, 2.9 V in, eta 0.9 is about 2.1 A, so 1 A
out has margin to spare. Output overvoltage protection trips at 5.5 V min: 5 V out is under it
but a feedback divider setting more than about 5.3 V is not.

Capacitors (p.15): input 10 uF X5R/X7R ceramic at VIN/PGND (the p.13 circuit uses 2 x 10 uF); output
3 x 22 uF nominal (no upper limit); VINA bypass 0.1 uF, not more than 0.22 uF. The library holds
10 uF at 50 V (CL31A106KBHNNNE, 1206) and 0.1 uF at 50 V, but 22 uF only at 25 V
(CL31A226KAHNNNE 1206, CL21A226MAQNNNE 0805) and 35 V (GMK325BJ226MM-P, 1210); no 22 uF at
50 V. Use the 25 V 1206 for the three outputs: at 5 V it keeps far more of its 22 uF than a
6.3 V 0603 would (TI warns of the DC-bias loss, p.13 Table 1 note 2).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VINA | power_in | in | -0.3 to 7 V abs max | control-stage supply, 1.8 to 5.5 V; tie to VIN through the bypass; 0.1 uF (max 0.22 uF) to GND. UVLO falling 1.4-1.6 V, 200 mV hysteresis | p.4; p.5; p.6; p.15 |
| 2 | GND | ground | - | 0 V reference | control/logic ground; join PGND at the PowerPAD | p.4 |
| 3 | FB | analog_in | in | -0.3 to 7 V abs max | feedback, regulates to 500 mV (495-505 mV) in PWM; divider from VOUT; keep R2 (FB to GND) about 200 kohm (p.15). 5 V out: R1 = 9 x R2, e.g. 1.8M over 200k | p.4; p.5; p.6 |
| 4,5 | VOUT | power_out | out | -0.3 to 7 V abs max | buck-boost output, 1.2 to 5.5 V; OVP 5.5-7 V; 3 x 22 uF to PGND at the pins; load disconnected in shutdown | p.4; p.5; p.6; p.15 |
| 6,7 | L2 | passive | - | -0.3 to 7 V abs max | inductor, output side; AC -3 to 10 V for under 10 ns | p.4; p.5 |
| 8,9 | L1 | passive | - | -0.3 to 7 V abs max | inductor, input side; AC -3 to 10 V for under 10 ns; HBM 500 V only on VIN, VINA, L1 | p.4; p.5 |
| 10,11 | VIN | power_in | in | -0.3 to 7 V abs max | power-stage supply, 1.8 to 5.5 V operating; start-up needs 1.8 V typ (2.0 V max); at least 10 uF at the pins. Average switch current limit 3.5 A min, 4.0 typ, 4.5 max (reduced below 2.3 V in) | p.4; p.5; p.6 |
| 12 | EN | logic_in | in | -0.3 to 7 V abs max | 1 = on, 0 = off (0.1 uA typ shutdown); VIH 1.2 V min, VIL 0.4 V max; must not be left open | p.4; p.5; p.6 |
| 13 | PS/SYNC | logic_in | in | -0.3 to 7 V abs max | 1 = forced fixed-frequency PWM, 0 = power save, clock 2.2-2.6 MHz = sync; VIH 1.2 V, VIL 0.4 V; must not be left open | p.4; p.5; p.6 |
| 14 | PG | logic_od | out | -0.3 to 7 V abs max | power good, open drain, 1 = good; VOL 0.4 V max at 10 uA; may be left open | p.4; p.5; p.6 |
| 15 | PGND | ground | - | 0 V | PowerPAD: power ground; solder it, vias to the ground plane (RthJC bottom 3.6 C/W, RthJA 41.8 C/W) | p.4; p.5 |
