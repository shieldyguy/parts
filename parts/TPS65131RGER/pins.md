# TPS65131RGER — TI split-rail converter: a boost (to +15 V) and an inverter (to -15 V) from 2.7 to 5.5 V, 1.95 A switches, 1.38 MHz, VQFN-24 4x4

- datasheet: datasheet.pdf — Texas Instruments TPS65130, TPS65131, SLVS493D, March 2004, revised January 2016
- package: QFN-24 (TI VQFN, RGE) 4x4 mm, 0.5 mm pitch, thermal pad (filed as pad 25, EP)
- supply pin: 4 (VIN)
- extracted: 2026-11-30

Drafted by Claude from the datasheet, 2026-11-30; Chris to ratify.

Two converters in one package, each with its own enable and its own power-save pin. The boost's
switch is to ground at INP: the inductor runs from the supply to INP and an external Schottky from
INP to VPOS. The inverter's switch is from INN to OUTN: the inductor runs from OUTN to ground and
an external Schottky from VNEG (anode) to OUTN (cathode). Neither diode is inside.
VPOS = 1.213 V x (1 + R1/R2), R2 from FBP to ground, under 200 k (Equation 1 p.13).
VNEG = -1.213 V x R3/R4, R3 from VNEG to FBN, R4 from FBN to VREF, under 200 k; FBN regulates to
0 V (Equation 2 p.13). Feed-forward capacitors: 6.8 us / R1 across R1, 7.5 us / R3 across R3
(Equations 11, 12 p.15). CP takes 10 nF and CN 4.7 nF to ground (8.2.2.6.2 p.15). VREF takes
220 nF (pin table p.3). VIN is fed through 100 ohm with 100 nF at the pin (Figure 8 p.11).
Inductors 4.7 uH typical, 3.3 to 6.8 uH is what the loop is made for (p.14). Peak inductor current,
Equations 3 and 4 p.13: boost VPOS x IPOS / (0.64 x VI); inverter (VI - VNEG) x INEG / (0.64 x VI).
With the boost disabled its output still stands at VI less a diode (inductor and diode are a DC
path) unless a P-FET on BSW opens it; without that FET, BSW is left open (7.3.4 p.9, 8.2.2.5 p.15).
Soft start: each switch limit ramps to its full value in about 1 ms (7.3.5 p.9). Overvoltage: a
converter stops when its feedback passes 5 % over nominal (7.3.6 p.9). No sequence is asked
between the two outputs. Thermal shutdown 150 C, 5 C hysteresis; RthJA 34.1 C/W, RthJC(bot)
2.8 C/W (6.4 p.4, 6.5 p.5). Typical maximum output current at 5 V in, read from Figures 2 and 4
p.6: about 550 mA at +15 V, about 380 mA at -15 V (Figure 41 p.21 shows -15 V collapsing near
340 mA at 5 V in).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | INP | power_in | in | Abs max -0.3 V to 17 V | boost switch node, with pin 24: inductor from the supply, Schottky anode. Switch to PGND 170 mΩ typ / 200 max at VPOS 10 V; limit 1.8 / 1.95 / 2.2 A | Pin Functions p.3; 6.1 p.4; 6.5 p.5 |
| 2 | PGND | ground | - | 0 V | power ground, with pin 3; wide plane, joined to the pad | Pin Functions p.3; 10.1 p.24 |
| 3 | PGND | ground | - | 0 V | as pin 2 | Pin Functions p.3 |
| 4 | VIN | power_in | in | Abs max -0.3 V to 6 V; 2.7 V to 5.5 V operating | control supply, through 100 ohm with 100 nF at the pin; UVLO 2.1 / 2.35 / 2.7 V; 300 uA typ, 500 max | Pin Functions p.3; 6.1, 6.3 p.4; 6.5 p.5; Figure 8 p.11 |
| 5 | INN | power_in | in | Abs max -0.3 V to 6 V; 2.7 V to 5.5 V operating | inverter switch input, with pin 6: the supply, 4.7 uF or more at the pins. Switch to OUTN 330 mΩ typ / 530 max at VIN 5 V; limit 1.8 / 1.95 / 2.2 A | Pin Functions p.3; 6.1, 6.3 p.4; 6.5 p.5; 8.2.2.3.1 p.14 |
| 6 | INN | power_in | in | as pin 5 | as pin 5 | Pin Functions p.3 |
| 7 | BSW | logic_out | out | Abs max -0.3 V to VIN + 0.3 V | gate drive for an external P-FET battery switch: low when ENP is high; 27 kΩ output resistance; left open when no FET is used | Pin Functions p.3; 6.1 p.4; 6.5 p.5; 8.2.2.5 p.15 |
| 8 | ENP | logic_in | in | Abs max -0.3 V to VIN + 0.3 V; 0 to 5.5 V operating | boost enable: high at 1.4 V or more, low at 0.4 V or less; 0.1 uA max | Pin Functions p.3; 6.1, 6.3 p.4; 6.5 p.5 |
| 9 | PSP | logic_in | in | Abs max -0.3 V to VIN + 0.3 V; 0 to 5.5 V operating | boost power-save: high allows pulse skipping at light load, low is fixed frequency; thresholds as ENP | Pin Functions p.3; 6.1 p.4; 7.4.1 p.10 |
| 10 | ENN | logic_in | in | Abs max -0.3 V to VIN + 0.3 V; 0 to 5.5 V operating | inverter enable; thresholds as ENP | Pin Functions p.3; 6.1, 6.3 p.4; 6.5 p.5 |
| 11 | PSN | logic_in | in | Abs max -0.3 V to VIN + 0.3 V; 0 to 5.5 V operating | inverter power-save: high allows it, low is fixed frequency; thresholds as ENP | Pin Functions p.3; 6.1 p.4; 7.4.1 p.10 |
| 12 | NC | nc | - | - | not connected inside | Pin Functions p.3 |
| 13 | OUTN | power_out | out | OUTN to INN: 24 V abs max across the switch (INN above OUTN) | inverter switch node, with pin 14: inductor to ground, Schottky cathode; swings from VIN down to VNEG less a diode | Pin Functions p.3; 6.1 p.4 |
| 14 | OUTN | power_out | out | as pin 13 | as pin 13 | Pin Functions p.3 |
| 15 | VNEG | analog_in | in | Abs max -17 V to VIN + 0.3 V; -15 V to -2 V operating | negative output sense; 100 uA typ, 120 max | Pin Functions p.3; 6.1, 6.3 p.4; 6.5 p.5 |
| 16 | FBN | analog_in | in | Abs max -0.3 V to VIN + 0.3 V | inverter feedback: regulates to 0 V, -24 to +24 mV; 50 nA typ | Pin Functions p.3; 6.1 p.4; 6.5 p.5 |
| 17 | VREF | analog_out | out | 1.2 V to 1.225 V | reference, 1.213 V typ at 10 uA: 220 nF to ground; the lower resistor of the negative divider returns here | Pin Functions p.3; 6.5 p.5 |
| 18 | CN | analog_out | out | Abs max -0.3 V to VIN + 0.3 V | inverter compensation: 4.7 nF to ground | Pin Functions p.3; 6.1 p.4; 8.2.2.6.2 p.15 |
| 19 | AGND | ground | - | 0 V | analog ground, joined to the PGND plane | Pin Functions p.3; 10.1 p.24 |
| 20 | NC | nc | - | - | not connected inside | Pin Functions p.3 |
| 21 | CP | analog_out | out | Abs max -0.3 V to VIN + 0.3 V | boost compensation: 10 nF to ground | Pin Functions p.3; 6.1 p.4; 8.2.2.6.2 p.15 |
| 22 | FBP | analog_in | in | Abs max -0.3 V to VIN + 0.3 V | boost feedback: regulates to 1.189 / 1.213 / 1.237 V; 50 nA typ | Pin Functions p.3; 6.1 p.4; 6.5 p.5 |
| 23 | VPOS | analog_in | in | Abs max -0.3 V to 17 V; VIN + 0.5 V to 15 V operating | positive output sense; 100 uA typ, 120 max | Pin Functions p.3; 6.1, 6.3 p.4; 6.5 p.5 |
| 24 | INP | power_in | in | as pin 1 | as pin 1 | Pin Functions p.3 |
| 25 | EP | ground | - | 0 V | thermal pad, joined to the PGND plane | 10.1 p.24 |

## Absolute maximum ratings

- VIN, INN to ground — -0.3 V to 6 V — 6.1 p.4
- VPOS, INP to ground — -0.3 V to 17 V — 6.1 p.4
- VNEG to ground — -17 V to VIN + 0.3 V — 6.1 p.4
- ENN, ENP, FBP, FBN, CN, CP, PSP, PSN, BSW to ground — -0.3 V to VIN + 0.3 V — 6.1 p.4
- OUTN to INN, across the inverter switch — -0.3 V to 24 V — 6.1 p.4
- junction — -40 to 150 C; 125 C recommended operating — 6.1, 6.3 p.4
