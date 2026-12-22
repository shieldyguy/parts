# SN74LVC08APWR — quad 2-input AND gate, 1.65 V to 3.6 V, 5.5 V tolerant inputs

- datasheet: datasheet.pdf — Texas Instruments SCAS283W, January 1993, revised July 2024
- package: TSSOP-14 (PW), 5.00 mm x 4.40 mm body
- supply pin: 14 (VCC)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; pins checked against Figure 4-1 and Table 4-1
(p.3-4), limits against 5.1 (p.5) and 5.4 (p.6).

Y = A AND B. The supply stops at 3.6 V: this is not a 5 V part, though its inputs take 5.5 V
(7.3.4 p.12), so it translates 5 V logic down to its own rail. Outputs are push-pull with clamp
diodes to both rails; inputs have a clamp to ground only (7.3.3 p.11). "All unused inputs of the
device must be held at VCC or GND" (5.4 note 1, p.6). No partial-power-down (Ioff) figure is given.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2,4,5,9,10,12,13 | A, B inputs | logic_in | in | Abs max -0.5 V to 6.5 V; operating 0 V to 5.5 V | 1A 1B, 2A 2B, 3A 3B, 4A 4B in pin order. VIH 2 V min and VIL 0.8 V max at VCC 2.7 V to 3.6 V. Leakage +-5 uA max to 85 C, +-20 uA to 125 C. Edge rate 8 ns/V at the slowest. 5 pF typ | Table 4-1 p.4; 5.1 p.5; 5.4 p.6; 5.7 p.7 |
| 3,6,8,11 | Y outputs | logic_out | out | Swings GND to VCC; abs max -0.5 V to VCC+0.5 V | 1Y, 2Y, 3Y, 4Y. At VCC 3 V: VOH 2.4 V min at -12 mA, 2.2 V min at -24 mA (2.25 and 2.0 V to 125 C); VOL 0.55 V max at 24 mA (0.8 V to 125 C). Within 0.2 V of each rail at 100 uA (0.3 V to 125 C). +-24 mA recommended at 3 V, +-50 mA abs max | Table 4-1 p.4; 5.1 p.5; 5.4 p.6; 5.7 p.7 |
| 7 | GND | ground | - | 0 V | Ground | Table 4-1 p.4 |
| 14 | VCC | power_in | in | Abs max -0.5 V to 6.5 V; operating 1.65 V to 3.6 V | 1 uA typ, 10 uA max to 85 C, 40 uA to 125 C quiescent. Cpd 10 pF per gate at 3.3 V | Table 4-1 p.4; 5.1 p.5; 5.4 p.6; 5.7 p.7; 5.10 p.8 |

## Absolute maximum ratings (5.1 p.5)

- VCC — -0.5 to 6.5 V; VI — -0.5 to 6.5 V; VO — -0.5 V to VCC + 0.5 V
- Input and output clamp current — -50 mA; continuous output current +-50 mA; through VCC or GND +-100 mA
- Ptot 500 mW, -40 to 125 C; for PW, derate 5.5 mW/K above 60 C
- TJ 150 C; Tstg -65 to 150 C
- ESD — HBM +-2000 V, CDM +-1000 V (5.2 p.5)

## Switching (5.9 p.8; A or B to Y, CL 50 pF, 500 ohm)

- VCC 3.3 V +-0.3 V: 1 ns min, 2.6 ns typ, 3.9 ns max at 25 C; 4.1 ns max -40 to 85 C; 5.5 ns max -40 to 125 C
- VCC 2.7 V: 3 ns typ, 4.6 ns max at 25 C; 4.8 ns to 85 C; 6 ns to 125 C
- Output skew tsk(o) at 3.3 V: 1 ns max to 85 C, 1.5 ns max to 125 C
- Thermal, PW: RθJA 150.8 C/W, RθJC(top) 56.0 C/W, RθJB 69.5 C/W (5.5 p.6)
