# LM74800QDRRRQ1 — ideal-diode controller for back-to-back N-FETs, adjustable overvoltage cutoff, 3-65 V (WSON-12)

- datasheet: datasheet.pdf — TI LM7480-Q1, SNOSD95C, revised December 2020
- package: WSON-12 (DRR), 3 x 3 mm, exposed pad RTN
- supply pin: 10 (VS)
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

DGATE drives the ideal-diode FET (source on A, drain on C); HGATE drives the load-disconnect
FET (source on OUT). Several limits are pin to pin rather than pin to ground; those stand in
Notes, because a capital pin name in the limit cell would be read as a rail. The pin-to-pin
abs max list (7.1 p.4): OUT to VS -65 to 16.5 V, CAP to VS -0.3 to 15 V, CAP to A -0.3 to
85 V, DGATE to A -0.3 to 15 V, HGATE to OUT -0.3 to 15 V, C to A -5 to 85 V. With A below
0 V the input pins' floor follows A: VSNS, SW, EN/UVLO, C, OV and OUT may go down to A and up
to 70 V above it.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | DGATE | analog_out | out | 0 to 13 V above pin 2 | V(DGATE)-V(A) 10/11.5/13 V for VS 5-65 V, 7 V min for VS 3-5 V; 20 mA peak source, 2670 mA peak sink; off within 0.5/0.875 us of V(A)-V(C) reaching -4.5 mV (V(AC_REV) -6.4 to -1.3 mV); regulates V(A)-V(C) at 10.5 mV (6.8-13.4); DGATE to A -0.3 to 15 V abs max | 7.1 p.4; 7.5 p.6; 7.6 p.6 |
| 2 | A | analog_in | in | -65 to 70 V abs max; -60 to 65 V operating | anode sense, to the ideal-diode FET's source; POR 2.2-2.6 V rising, 2.0-2.4 V falling; leakage 19/112 uA at 0 to -65 V | 7.1 p.4; 7.3 p.4; 7.5 p.5-6 |
| 3 | VSNS | analog_in | in | -0.3 to 70 V abs max | battery-sense switch terminal, 10/19.5/46 Ohm to SW while EN/UVLO is high; 10 mA abs max; tie to SW and VS when unused | 6 p.3; 7.1 p.4; 7.5 p.5 |
| 4 | SW | analog_in | in | -0.3 to 70 V abs max | the switched end of the sense ladder; off when EN/UVLO is low | 6 p.3; 7.1 p.4 |
| 5 | OV | analog_in | in | -0.3 to 70 V abs max; trips at 1.195-1.267 V rising, releases at 1.091-1.159 V | HGATE pulled low 3.98 us typ / 5.4 us max after OV rises (LM74800), back on 2.95 us after it falls; leakage 53/200 nA | 7.1 p.4; 7.5 p.5-6; 7.6 p.7 |
| 6 | EN/UVLO | logic_in | in | -0.3 to 70 V abs max; 0 to 65 V operating | below 0.3-0.93 V: shutdown, 2.87/5 uA; 1.195-1.267 V rising enables HGATE; 52/200 nA; tie to VS for always on | 7.1 p.4; 7.3 p.4; 7.5 p.5 |
| 7 | GND | ground | - | 0 V | system ground | 6 p.3 |
| 8 | HGATE | analog_out | out | 0 to 14.5 V above pin 9 | V(HGATE)-V(OUT) 10/11.1/14.5 V for VS 5-65 V, 7 V min for VS 3-5 V; 39/55/75 uA source; 168/260 mA sink when OV trips; HGATE to OUT -0.3 to 15 V abs max | 7.1 p.4; 7.5 p.6 |
| 9 | OUT | analog_in | in | -0.3 to 70 V abs max | source of the load-disconnect FET; OUT to VS -65 to 16.5 V abs max | 6 p.3; 7.1 p.4 |
| 10 | VS | power_in | in | -1 to 70 V abs max; 3 to 65 V operating | IQ 413/495 uA at 24 V; POR 2.4-2.85 V rising, 1.9-2.3 V falling; at least 1 uF to ground in common-source use (10.3.2.3 p.30) | 7.1 p.4; 7.3 p.4; 7.5 p.5 |
| 11 | CAP | power_out | out | VS+11 to VS+14.1 V | charge pump, on at CAP-VS 11-13.2 V and off at 11.9-14.1 V; 1.3/2.7 mA source; driver UVLO 5.4-7.9 V rising, 4.4-6.6 V falling; 100 nF minimum to VS, at least 10x the two FETs' Ciss (10.3.2.1 p.30) | 7.5 p.6; 9.3.1 p.13 |
| 12 | C | analog_in | in | -0.3 to 70 V abs max | cathode sense, to the ideal-diode FET's drain; C to A -5 to 85 V abs max; leakage 4/8.77/32 uA at A -14 V, C 12 V (LM74800) | 7.1 p.4; 7.5 p.6 |
| 13 | RTN | nc | - | -65 to 0.3 V abs max | exposed pad; leave it unconnected: grounding it disables reverse protection | 6 p.3; 7.1 p.4; 10.4 p.32 |

Thermal: RθJA 60.9 C/W, RθJC(bot) 7.1 C/W (7.4 p.5). Junction -40 to 150 C (7.1 p.4).
