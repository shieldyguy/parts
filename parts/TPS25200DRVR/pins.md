# TPS25200DRVR — TI 5 V eFuse: 20 V input, 5.4 V output clamp, 7.6 V cut-off, adjustable current limit to 2.9 A, WSON-6 2x2

- datasheet: datasheet.pdf — Texas Instruments TPS25200, SLVSCJ0F, March 2014, revised July 2025
- package: WSON-6 (DRV) 2x2 mm, 0.65 mm pitch, thermal pad (filed as pad 7, EP)
- supply pin: 6 (IN)
- extracted: 2026-11-30

Drafted by Claude from the datasheet, 2026-11-30; Chris to ratify.

A 60 mohm N-channel switch from IN to OUT with four ranges of input (7.4 p.12): under 2.35 V off (UVLO);
2.35 to 5.4 V a plain current-limited switch; 5.4 V to 7.6 V the output is held at the clamp, 5.25 / 5.4 /
5.55 V (measured with 1 uF and 100 ohm, 5.5 p.5); over the lockout, 6.8 / 7.6 / 8.45 V, the switch opens.
The clamp is a slow loop: a fast step of the input while the switch is on reaches the output before it
acts (Figure 8-3 p.15: a 5 to 15 V step at 1 V/us peaks about 8.4 V on 5 to 10 uF, 7 V on 20 uF, 6 V on
47 uF; Figure 8-7 p.19: a 5 to 8 V step on 4.7 uF reaches 8 V and takes over 100 us to come down).
Made for the device end of a USB cable: it "can withstand the transient without a bypass bulk capacitor,
or other external overvoltage protection components at input side" when hot plugged (8.1 p.13).
Current limit by RILIM to ground, 33 k to 1100 k: 33 k 2773 / 2952 / 3127 mA, 40.2 k 2270 / 2423 / 2570,
56 k 1620 / 1740 / 1860, 80.6 k 1110 / 1206 / 1300, 150 k 590 / 647 / 710 (5.5 p.4); between the rows,
Equation 1 p.15. In limit it holds the current and lets the output fall; it cycles on its 135 C sensor if
the overload stays (7.3.3 p.11). Turn-on: 5.12 ms typ, 7.3 max from enable; output rise 2.05 ms typ,
3.2 max (1 uF, 100 ohm; no minimum is given) (5.6 p.6). Off: 480 ohm discharges OUT, and it blocks
reverse current (7.1 p.10, 7.3.5 p.12). RthJA 66.5 C/W (5.4 p.4). Thermal shutdown 155 C, 135 C in limit.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT | power_out | out | Abs max -0.3 V to 7 V | protected output; 2.6 A continuous; low-ESR ceramic, more of it lowers the peak a fast input step leaves (Figure 8-3) | Pin Functions p.3; 5.1 p.3; 5.3 p.4; 8.2.2.2 p.15 |
| 2 | ILIM | analog_out | out | Abs max -0.3 V to 7 V | resistor to ground sets the limit, 33 k to 1100 k, 1 %; short traces; sources 150 uA at most | Pin Functions p.3; 5.1 p.3; 8.2.2.3 p.14 |
| 3 | FAULT# | logic_od | out | Abs max -0.3 V to 7 V | open drain, low on over-current (8 ms deglitch), over-temperature or lockout; not asserted in clamp; 10 mA continuous | Pin Functions p.3; 5.1 p.3; 5.3 p.4; 7.3.4 p.12 |
| 4 | EN | logic_in | in | Abs max -0.3 V to 7 V; 0 to 6.5 V operating | on at 1.9 V or more, off at 0.6 V or less; never open; to IN only through a large resistor (300 k), an internal 6.4 V zener then holds it | Pin Functions p.3; 5.1 p.3; 5.5 p.4; 7.3.1 p.11 |
| 5 | GND | ground | - | 0 V | ground; joined to the pad | Pin Functions p.3 |
| 6 | IN | power_in | in | Abs max -0.3 V to 20 V; 2.5 V to 6.5 V operating | input; 0.1 uF or more of ceramic at the pin; UVLO 2.35 typ / 2.45 max rising; 143 uA typ on, 1 mA typ at 20 V | Pin Functions p.3; 5.1 p.3; 5.3 p.4; 5.5 p.5 |
| 7 | EP | ground | - | 0 V | thermal pad, internally ground; to the ground plane | Pin Functions p.3; 8.4.1 p.20 |

## Absolute maximum ratings

- IN to ground — -0.3 V to 20 V — 5.1 p.3
- OUT, EN, ILIM, FAULT to ground — -0.3 V to 7 V — 5.1 p.3
- IN to OUT — -7 V to 20 V — 5.1 p.3
- FAULT sink — 25 mA; ILIM source — 150 uA — 5.1 p.3
