# SGM4917AYTQ16G/TR — SG Micro capless stereo headphone amplifier, external gain (A version), TQFN-16 3x3

- datasheet: datasheet.pdf — SGM4917, JULY 2017 (LCSC's copy, C2831720)
- package: TQFN-3x3-16L, 0.5 mm pitch, EP 1.6-1.8 mm (p.11); filed footprint
  TQFN-16_L3.0-W3.0-P0.50-BL-EP1.7, EP pad numbered 17
- supply pin: 9 (SVDD), 1 (PVDD)
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against pp.2, 3 and 4.

Sources: "p.2" = Package/Ordering Information and Absolute Maximum Ratings; "p.3" = Pin
Description; "p.4" = Electrical Characteristics (5 V); "p.8"/"p.9" = Typical Application notes.

The JLC part C2831720 is SGM4917AYTQ16G/TR: the A (adjustable, external gain) version, TQFN
3x3 16-lead, marking 4917AQ, reels of 3000 (p.2). SGM4917BYTQ16G/TR is the fixed -2 V/V one.
A footprint-compatible second source for LPA4722AQVF, pin for pin; pin 11 is SVSS (BIAS on
the LPA4722A). Differences a design must allow for: supply 2.7 V min; 80 mW into 32 ohm;
SHDN# VIH 1.2 V / VIL 0.4 V; 3.2 ms to full operation; output offset up to 5.5 mV; and the
maker's rule that a 10 kohm resistor sits in series with SHDN# (p.8 and p.9 note 3), which a
board laid out for the LPA4722A must carry for this part to be a drop-in. The SVDD bypass loop
must be shorter than 1.2 cm (note 1). All reference capacitors are 1 uF.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | PVDD | power_in | in | -0.3 to 6 V abs max | charge-pump supply, 2.7 to 5.5 V; 1 uF to PGND at the pin; PVDD to SVDD within 0.3 V | p.2; p.3 |
| 2 | C1P | passive | - | -0.3 to PVDD+0.3 | flying capacitor + | p.2; p.3 |
| 3 | PGND | ground | - | -0.3 to 0.3 V | power ground | p.2; p.3 |
| 4 | C1N | passive | - | -6.3 to 0.3 V | flying capacitor -; abs max PVSS-0.3 to +0.3 V | p.2; p.3 |
| 5 | PVSS | power_out | out | -6 to 0.3 V | charge-pump output; connect to SVSS (11) | p.2; p.3 |
| 6 | SGND | ground | - | 0 V reference | signal ground | p.3 |
| 7 | INR+ | analog_in | in | -5.3 to SVDD+0.3 | right non-inverting input; abs max SVSS-0.3 to SVDD+0.3 V | p.2; p.3 |
| 8 | INR- | analog_in | in | -5.3 to SVDD+0.3 | right inverting input; gain set by external RIN/RF | p.2; p.3 |
| 9 | SVDD | power_in | in | -0.3 to 6 V abs max | amplifier supply (also 13), 2.7 to 5.5 V; 1 uF to SGND within 1.2 cm loop; Iq 2.7 mA typ, 3.7 mA max; shutdown 0.01 uA typ, 8 uA max | p.2; p.3; p.4 |
| 10 | OUTR | analog_out | out | -5.3 to SVDD+0.3 | right output, ground-centred; 80 mW into 32 ohm at 5 V, THD+N 0.1%; short to GND or VDD continuous; offset -5.5 to 5.5 mV | p.2; p.3; p.4 |
| 11 | SVSS | power_in | in | -6 to 0.3 V | amplifier negative supply; connect to PVSS | p.2; p.3 |
| 12 | OUTL | analog_out | out | -5.3 to SVDD+0.3 | left output, as OUTR | p.2; p.3 |
| 13 | SVDD | power_in | in | -0.3 to 6 V abs max | as pin 9 | p.2; p.3 |
| 14 | INL- | analog_in | in | -5.3 to SVDD+0.3 | left inverting input | p.2; p.3 |
| 15 | INL+ | analog_in | in | -5.3 to SVDD+0.3 | left non-inverting input | p.2; p.3 |
| 16 | SHDN# | logic_in | in | -0.3 to SVDD+0.3 | active-low shutdown; VIH 1.2 V min, VIL 0.4 V max; 3.2 ms to full operation; drive through 10 kohm in series (maker's rule) | p.2; p.3; p.4; p.8 |
| 17 | EP | passive | - | 0 V | exposed pad: GND or floating | p.3 |
