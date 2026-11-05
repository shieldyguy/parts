# LM2596SX-5.0/NOPB — TI 5 V fixed 3 A 150 kHz step-down (buck) regulator, TO-263-5

- datasheet: datasheet.pdf — TI SNVS124C, revised April 2013
- package: DDPAK/TO-263-5 (KTT), tab is GND
- supply pin: 1 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. VIN 4.5 to 40 V operating (7 V min for the 5 V version's regulation spec). Symbol pin 6 is the metal tab, GND per Figure 2.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VIN | power_in | in | 45 V abs max; 4.5 to 40 V operating | supply and switch input; needs a low-ESR input bulk cap; ESD 2 kV HBM | Figure 2 p.2; Abs. Max. Ratings p.2; Operating Conditions p.2 |
| 2 | OUTPUT | power_out | out | -1 to VIN | switch node (internal PNP/Darlington switch to VIN), drives the inductor and catch diode; output to ground steady state -1 V abs max; VSAT 1.16 V typ / 1.5 V max at 3 A; current limit 4.5 A typ (3.4 A min); 150 kHz | Figure 2 p.2; Abs. Max. Ratings p.2; Electrical Characteristics p.4 |
| 3,6 | GND | ground | - | 0 V | ground; pin 6 is the metal tab | Figure 2 p.2 |
| 4 | FB | analog_in | in | -0.3 to 25 V | feedback, connect to the regulated 5 V output (internal divider in the fixed version); VOUT 4.75 to 5.25 V over temperature, 7 to 40 V in, 0.2 to 3 A | Figure 2 p.2; Abs. Max. Ratings p.2; LM2596-5.0 Electrical Characteristics p.3 |
| 5 | ON#/OFF | logic_in | in | -0.3 to 25 V | shutdown, low = on; threshold 1.3 V typ, below 0.6 V on, above 2.0 V off; 5 uA at 2.5 V; standby 80 uA typ | Figure 2 p.2; Abs. Max. Ratings p.2; Electrical Characteristics p.5 |
