# GS4917-AFR — Gainsil capless stereo headphone amplifier, external gain (A version), QFN-16 3x3

- datasheet: datasheet.pdf — GS4917, April 2024 REV_V0 (LCSC's copy, C22384613)
- package: QFN3X3-16, 0.5 mm pitch, EP 1.65 mm nominal, 0.55 mm thick (p.9); filed footprint
  WQFN-16_L3.0-W3.0-P0.50-TL-EP1.7, EP pad numbered 17
- supply pin: 9 (SVDD), 1 (PVDD)
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against pp.2, 3 and 4.

Sources: "p.2" = Absolute Maximum Ratings; "p.3" = Pin Description; "p.4" = Electrical
Characteristics (5 V); "p.8" = Typical Application Circuit and notes.

A footprint-compatible second source for LPA4722AQVF: same pin numbers and jobs, pin 11 named
SVSS (BIAS on the LPA4722A). The -AFR is the external-gain version (GS4917-BFR is fixed -2 V/V
with 15k/30k inside); the gain resistors stay on the board. Differences from the LPA4722A that
a design must allow for: supply 2.7 V min (not 2.5 V); 80 mW into 32 ohm (not 194 mW); SHDN#
VIH 1.2 V min and VIL 0.4 V (LPA4722A 1.0 / 0.6); 3.2 ms to full operation (LPA4722A 0.5 ms);
0.55 mm thin body. The SVDD bypass loop (C3, SVDD, GND) must be shorter than 1.2 cm or it will
not start at high supply voltage (p.8 note 1). All reference capacitors are 1 uF.

The filed footprint is drawn turned 90 degrees from the LPA4722AQVF's and the SGM4917's (pin 1
on the left edge, not the bottom): to second-source it on a board laid out for the LPA4722A,
change the BOM line, not the footprint, and turn the CPL rotation by 90 degrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | PVDD | power_in | in | -0.3 to 6 V abs max | charge-pump supply, 2.7 to 5.5 V; 1 uF to PGND at the pin; PVDD to SVDD within 0.3 V | p.2; p.3 |
| 2 | C1P | passive | - | -0.3 to PVDD+0.3 | flying capacitor +, 1 uF to C1N | p.2; p.3 |
| 3 | PGND | ground | - | -0.3 to 0.3 V | power ground | p.2; p.3 |
| 4 | C1N | passive | - | -6.3 to 0.3 V | flying capacitor -; abs max PVSS-0.3 to +0.3 V | p.2; p.3 |
| 5 | PVSS | power_out | out | -6 to 0.3 V | charge-pump output; connect to SVSS (11); 1 uF to PGND | p.2; p.3 |
| 6 | SGND | ground | - | 0 V reference | signal ground | p.3 |
| 7 | INR+ | analog_in | in | -5.3 to SVDD+0.3 | right non-inverting input; abs max SVSS-0.3 to SVDD+0.3 V | p.2; p.3 |
| 8 | INR- | analog_in | in | -5.3 to SVDD+0.3 | right inverting input; gain set by external RIN/RF on the -AFR | p.2; p.3 |
| 9 | SVDD | power_in | in | -0.3 to 6 V abs max | amplifier supply (also 13), 2.7 to 5.5 V; 1 uF to SGND within 1.2 cm loop; Iq 2.7 mA typ, 4 mA max; shutdown 0.01 uA typ, 8 uA max | p.2; p.3; p.4; p.8 |
| 10 | OUTR | analog_out | out | -5.3 to SVDD+0.3 | right output, ground-centred; 80 mW into 32 ohm at 5 V, THD+N 0.1%; short to GND or VDD continuous; 2 kohm in shutdown; drives 200 pF | p.2; p.3; p.4 |
| 11 | SVSS | power_in | in | -6 to 0.3 V | amplifier negative supply; connect to PVSS; PVSS to SVSS within 0.3 V | p.2; p.3 |
| 12 | OUTL | analog_out | out | -5.3 to SVDD+0.3 | left output, as OUTR | p.2; p.3 |
| 13 | SVDD | power_in | in | -0.3 to 6 V abs max | as pin 9 | p.2; p.3 |
| 14 | INL- | analog_in | in | -5.3 to SVDD+0.3 | left inverting input | p.2; p.3 |
| 15 | INL+ | analog_in | in | -5.3 to SVDD+0.3 | left non-inverting input | p.2; p.3 |
| 16 | SHDN# | logic_in | in | -0.3 to SVDD+0.3 | active-low shutdown; VIH 1.2 V min, VIL 0.4 V max; 3.2 ms to full operation | p.2; p.3; p.4 |
| 17 | EP | passive | - | 0 V | exposed pad: connect to GND or leave floating | p.3 |
