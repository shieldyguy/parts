# OPA1622IDRCR — TI dual audio op amp for headphones, bipolar inputs, with an enable pin

- datasheet: datasheet.pdf — Texas Instruments OPA1622, SBOS727B, November 2015, revised May 2016
- package: DRC, 10-pin VSON 3 x 3 mm with thermal pad — matches the filed footprint VSON-10_L3.0-W3.0-P0.50-BL-EP1.65
- supply pin: 2 (V+)
- extracted: 2026-11-30

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | +IN A | analog_in | in | (V-) + 1.5 V to (V+) - 1 V common mode; abs max (V-) - 0.5 V to (V+) + 0.5 V | bias current 1.2 uA typ, 2.0 max at 25 C (2.2 over -40 to 125 C); offset current 10 nA typ, 50 max (80 over temperature); offset voltage 100 uV typ, 500 max. Back-to-back diodes across the two inputs: differential abs max 0.5 V, and past that the current must be held to 10 mA. Noise 2.8 nV/rtHz and 0.8 pA/rtHz at 1 kHz | p.3; 6.1 p.4; 6.5 p.5-6; 7.3.5 p.17 (figure 45) |
| 2 | V+ | power_in | in | 4 to 36 V across V+ and V- (2 to 18 V a side); abs max 40 V | 2.6 mA typ, 3.3 max per channel enabled (4.2 over temperature); 5 uA typ, 10 max per channel shut down. 0.1 uF at each supply pin. Ramp the two supplies together | p.3; 6.1, 6.3 p.4; 6.5 p.6; 7.4.2 p.18 |
| 3 | GND | ground | - | 0 V; abs max (V-) - 0.5 V to (V+) + 0.5 V | reference for EN's thresholds and for the internal compensation: a quiet ground. ESD diodes to both supplies | p.3; 7.3.4 p.16 (figure 43) |
| 4 | V- | power_in | in | as pin 2 | the thermal pad is on this net | p.3; 6.3 p.4 |
| 5 | +IN B | analog_in | in | as pin 1 | second half | p.3 |
| 6 | -IN B | analog_in | in | as pin 1 | second half | p.3 |
| 7 | OUT B | analog_out | out | (V-) + 0.8 V to (V+) - 0.8 V with no load, 0.9 V from each rail into 600 ohm (typ) | short-circuit +145 / -130 mA typ at 18 V a side, continuous to mid-supply for one amplifier; output current and capacitive load by curves (figures 24, 38, 39). Shut down, the output is NOT high impedance: a signal put on it can power the output stage | 6.1 p.4; 6.5 p.6; 7.4 p.18 |
| 8 | EN | logic_in | in | abs max (V-) - 0.5 V to (V+) + 0.5 V; high above 0.82 V typ (0.95 V max over -40 to 125 C), low below 0.78 V typ (0.65 V min over temperature), measured from GND | low is shutdown, high is enabled. Never left floating (the amplifier then stays off). Draws about (VEN - 0.7 V) / 700 k: 1.5 uA typ at 1.8 V. Diodes to both supplies. Output blips of about 20 to 30 mV for under 1 us at each transition (32 ohm load). Hold it low while the supplies ramp | 6.5 p.6; 7.3.4 p.16 (equation 4, figure 43); 7.4.1, 7.4.2 p.18 (figures 46 to 48) |
| 9 | OUT A | analog_out | out | as pin 7 | first half | p.3 |
| 10 | -IN A | analog_in | in | as pin 1 | first half | p.3 |
| 11 | EP | power_in | in | as pin 4 | thermal pad: connect to V-, and solder it for the specified performance | p.3 |

Other figures (6.5 p.5-6): gain-bandwidth 32 MHz at G = 1000, 8 MHz at G = 1; slew 10 V/us; open-loop gain 120 dB typ into 32 ohm at 5 V a side; THD+N -116 dB at 10 mW into 32 ohm. Specified -40 to 125 C; junction to ambient 47.6 C/W. Not in the datasheet: how long the chip takes to turn on or off after EN crosses, the output's impedance when shut down, a tolerance on the 700 k of the EN pin.
