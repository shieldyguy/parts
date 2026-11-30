# CH224Q — USB Power Delivery sink controller (PD3.2 SPR/EPR, PPS, BC1.2), DFN-10 2x2

- datasheet: datasheet.pdf — WCH CH224DS1 V2.1 (Chinese; CH224Q/CH224A/CH224K/CH224D/CH221K in one manual)
- package: DFN-10 2x2 mm, 0.4 mm pitch, exposed pad (the manual's pin 0; filed as pad 11, EP)
- supply pin: 1 (VHV)
- extracted: 2026-11-30

Drafted by Claude from the manual, 2026-11-30; Chris to ratify. The manual is thin: it gives no
CC threshold or PG sink-current figures, and does not say what PG does when a source lacks the
requested voltage (it then takes the next lower one, by the PD rules; not stated in the manual).
Request by one resistor from CFG1 to GND (Table 5-1 p.5): 6.8k 9 V, 24k 12 V, 56k 15 V,
120k 20 V, 210k 28 V; CFG2 and CFG3 may then float. Rd on CC1/CC2 is inside the chip.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VHV | power_in | in | Abs max -0.5 V to 32 V; operating 3.3 V to 30 V | supply, straight from the connector's VBUS (no series resistor on the Q and A); 1 uF to GND rated for the highest contract; 1.8 mA typ, 12 mA max; overvoltage reset at 32/33/34 V; POR 2.2/2.4/2.65 V | Table 4-1 p.3; 8.1.1, 8.2.1 p.13-14 |
| 2 | CFG2/SCL | logic_in | in | Abs max -0.5 V to 6.5 V | level config 2 or I2C clock; internal pull-up 7/10/15 k; floats with single-resistor config | Table 4-1 p.3; 5.2 p.5; 8.1.1 p.13 |
| 3 | CFG3/SDA | logic_io | inout | Abs max -0.5 V to 6.5 V | level config 3 or I2C data; internal pull-up; floats with single-resistor config | Table 4-1 p.3; 5.2 p.5; 8.1.1 p.13 |
| 4 | DP | logic_io | inout | Abs max -0.5 V to 3.8 V | USB D+, for BC1.2 and the proprietary fast-charge protocols; PD alone does not need it | Table 4-1 p.3; 8.1.1 p.13 |
| 5 | DM | logic_io | inout | Abs max -0.5 V to 3.8 V | USB D- | Table 4-1 p.3; 8.1.1 p.13 |
| 6 | CC2 | logic_io | inout | Abs max -0.5 V to 32 V | Type-C CC2 | Table 4-1 p.3; 8.1.1 p.13 |
| 7 | CC1 | logic_io | inout | Abs max -0.5 V to 32 V | Type-C CC1 | Table 4-1 p.3; 8.1.1 p.13 |
| 8 | VBUS | analog_in | in | Abs max -0.5 V to 32 V | voltage sense; must be shorted to VHV | Table 4-1 p.3; 8.1.1 p.13 |
| 9 | CFG1 | analog_in | in | Abs max -0.5 V to 3.8 V | request resistor to GND (table above); high (100k to VHV) asks 5 V | Table 4-1 p.3; 5.2 p.5; 8.1.1 p.13 |
| 10 | PG | logic_od | out | Abs max -0.5 V to 32 V | power good, active low, open drain; sink current not given | Table 4-1 p.3; 8.1.1 p.13 |
| 11 | EP | ground | - | 0 V | ground and thermal pad (the manual's pin 0) | Table 4-1 p.3 |

## Absolute maximum ratings

- VHV, PG, VBUS, CC1, CC2 — -0.5 V to 32 V — 8.1.1 p.13
- DP, DM, CFG1 — -0.5 V to 3.8 V — 8.1.1 p.13
- CFG2, CFG3 — -0.5 V to 6.5 V — 8.1.1 p.13
- total dissipation — 300 mW — 8.1.1 p.13
- ambient — -40 to 105 C — 8.1.1 p.13
