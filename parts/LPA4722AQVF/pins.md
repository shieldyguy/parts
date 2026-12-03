# LPA4722AQVF — LowPowerSemi ground-centred (DirectDrive) stereo headphone/line driver, differential inputs, TQFN-16 3x3

- datasheet: datasheet.pdf — LPA4722A Preliminary Datasheet, jul.-2018 (LCSC's copy, C517163)
- package: TQFN-16-EP 3x3x0.75 mm, 0.5 mm pitch, EP 1.65 mm nominal (p.14); filed footprint
  TQFN-16_L3.0-W3.0-P0.50-BL-EP1.5, EP pad numbered 17
- supply pin: 9 (SVDD), 1 (PVDD)
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against pp.2, 4 and 5.

Sources: "p.2" = Pin Description; "p.3" = Typical Application Circuit; "p.4" = Absolute Maximum
Ratings and Recommended Operating Conditions; "p.5" = Electrical Characteristics (PVDD = SVDD = 5 V).

A MAX4410-style part: an internal charge pump makes PVSS about -PVDD, BIAS (the amplifiers'
negative rail, the clones' SVSS) is tied to PVSS, and the outputs swing about 0 V, so a jack's
sleeve goes straight to ground with no coupling capacitor. Gain is set by external resistors
(p.3 circuit: 20k in, 20k feedback, gain -1). Every capacitor in the reference circuit is 1 uF
X5R/X7R (C1 flying, C2 PVSS hold, C8/C9 supply bypass, input couplers): the library's 1 uF 50 V
0603 (CL10A105KB8NNNC) covers them all. Footprint-compatible with GS4917-AFR and
SGM4917AYTQ16G/TR pin for pin (pin 11 is named BIAS here, SVSS there; same job).

Odd in the sheet: the headline is 194 mW into 32 ohm (p.1, p.5), more than twice the 80 mW
the GS4917 and SGM4917 claim for the same die topology; the description says 5 mA supply
current, the table 3 mA; the charge pump is 450 kHz in one paragraph and 500 kHz in another and
the table; the thermal text quotes a 145 C TJ(max) and a TSSOP that this part does not come in.
Read it as a lightly edited copy of the MAX4410 sheet and trust the tables over the prose.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | PVDD | power_in | in | -0.3 to 6 V abs max | charge-pump supply; operating 2.5 to 5.5 V; 1 uF to PGND at the pin. Tie to SVDD | p.2; p.4 |
| 2 | C1P | passive | - | -0.3 to PVDD+0.3 | flying capacitor +, 1 uF to C1N | p.2; p.4 |
| 3 | PGND | ground | - | -0.3 to 0.3 V | power ground; join SGND at the ground plane | p.2; p.4 |
| 4 | C1N | passive | - | -6.3 to 0.3 V | flying capacitor -; abs max PVSS-0.3 to +0.3 V | p.2; p.4 |
| 5 | PVSS | power_out | out | -6 to 0.3 V | charge-pump output, about -PVDD; 1 uF to PGND; tie to BIAS (11) | p.2; p.4 |
| 6 | SGND | ground | - | 0 V reference | signal ground; inputs and outputs are referred to it | p.2 |
| 7 | INR+ | analog_in | in | -5.3 to SVDD+0.3 | right non-inverting input; abs max BIAS-0.3 to SVDD+0.3 V (BIAS = -5 V at 5 V supply). Single-ended use: AC-coupled to ground through the gain network (p.3) | p.2; p.4 |
| 8 | INR- | analog_in | in | -5.3 to SVDD+0.3 | right inverting input; gain = -RF/RIN, external resistors; CMRR -86 dB typ | p.2; p.4; p.5 |
| 9 | SVDD | power_in | in | -0.3 to 6 V abs max | amplifier supply (also pin 13); 2.5 to 5.5 V; 1 uF to SGND at the pin; Iq 3 mA typ at 5 V, 0.3 uA in shutdown | p.2; p.4; p.5 |
| 10 | OUTR | analog_out | out | -5.3 to SVDD+0.3 | right output, ground-centred; 194 mW into 32 ohm at 5 V, THD+N 0.1% typ; output short to GND or VDD continuous; 10 kohm in shutdown; drives up to 200 pF | p.2; p.4; p.5 |
| 11 | BIAS | power_in | in | -6 to 0.3 V | amplifier negative supply; connect to PVSS (5). Abs max PVSS to BIAS 0 V: never drive it apart from PVSS | p.2; p.4 |
| 12 | OUTL | analog_out | out | -5.3 to SVDD+0.3 | left output, as OUTR | p.2; p.4; p.5 |
| 13 | SVDD | power_in | in | -0.3 to 6 V abs max | as pin 9 | p.2; p.4 |
| 14 | INL- | analog_in | in | -5.3 to SVDD+0.3 | left inverting input, as INR- | p.2; p.4 |
| 15 | INL+ | analog_in | in | -5.3 to SVDD+0.3 | left non-inverting input, as INR+ | p.2; p.4 |
| 16 | SHDN# | logic_in | in | -0.3 to SVDD+0.3 | active-low shutdown; VIH 1.0 V min, VIL 0.6 V max; 0.5 ms to full operation. Do not float | p.2; p.4; p.5 |
| 17 | EP | passive | - | 0 V | exposed pad: connect to PGND or leave unconnected | p.2 |
