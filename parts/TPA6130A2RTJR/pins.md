# TPA6130A2RTJR — TI DirectPath (ground-centred) stereo headphone amp, I2C volume, WQFN-20 4x4

- datasheet: datasheet.pdf — TI SLOS488F, TPA6130A2, November 2006, revised March 2015 (ti.com)
- package: WQFN-20 (RTJ) 4.00 x 4.00 mm, 0.5 mm pitch (p.1, p.4); filed footprint
  QFN-20_L4.0-W4.0-P0.5-TL-EP, exposed pad 2.4 x 2.4 mm numbered 21
- supply pin: 20 (VDD, charge pump), 12 (VDD, analog)
- I2C address: 1100000 binary, 0x60 (7-bit), fixed, no address pin (p.25)
- extracted: 2026-12-06

Drafted by Claude from the datasheet, 2026-12-06; checked against pp.4, 5, 6, 16 and 21-27.

Sources: "p.4" = Pin Configuration and Functions; "p.5" = Absolute Maximum Ratings, Recommended
Operating Conditions, Thermal Information; "p.6" = Electrical and Operating Characteristics
(VDD 3.6 V, 16 ohm unless noted); "p.7" = I2C timing; "p.12" = Figures 28-30, output power and
swing against load; "p.13" = Figure 33, input impedance against gain; "p.16" = functional modes
and the power-up default; "p.17" = gain table; "p.18" = I2C pull-ups; "p.21-23" = register map;
"p.24" = Figure 45, typical application; "p.25" = design procedure; "p.27" = layout.

A charge pump (CPP/CPN flying cap, CPVSS hold cap) makes a negative rail, so the outputs swing
about 0 V and the jack's sleeve goes straight to ground: no output caps. Gain is internal and
set over I2C: 64 audio-taper steps, -59.5 dB to +4.0 dB, plus mute (p.17). Inputs are
differential with internal bias; each input wants its own blocking cap (Figure 45 draws 0.47 uF
on all four). Single-ended: signal into INM, INP AC-grounded near the source through a cap
matched to INM's (p.4). Every supply cap is 1 uF low-ESR ceramic: VDD 20 to GND 19, VDD 12 to
GND 13, CPVSS to GND, and the flying cap (p.4, p.24, p.25); a 10 uF near the part is optional
("unnecessary in most applications", p.25).

Power-up default, after VDD or after SD goes high (p.16, p.21-22): charge pump on, both
amplifiers disabled, both channels muted, volume 000000 (-59.5 dB), stereo mode, outputs not
Hi-Z. Silence until two writes: register 1 = 0xC0 (HP_EN_L, HP_EN_R, stereo, SWS 0) and
register 2 = the volume with bits 7:6 clear (0x35 = +0.1 dB, 0x3F = +4.0 dB). Pulling SD low
clears every register (p.16). Startup from shutdown 5 ms (p.6).

Output power, stereo, THD+N 1 %, 1 kHz: 16 ohm 60 / 127 / 138 mW per channel at 2.5 / 3.6 / 5 V
(table p.6); 32 ohm read off Figure 28 (p.12) about 34 mW at 2.5 V and about 85 mW at both 3.6
and 5 V (the curves merge past 20 ohm; Figure 30 gives about 4.0 Vpp at 3.6 V and 4.8 Vpp at
5 V into 32 ohm, 62 and 90 mW). No 3.3 V figure: between the 2.5 and 3.6 V curves, about 100 mW
into 16 ohm and 55 to 60 mW into 32 ohm. Swing tops out near 5.4 Vpp at 5 V (Figure 30).

Odd in the sheet: SD's VIL is 0.35 V max, well under the I2C pins' 0.6 V (p.5); "when the bus
level is 5 V, pull-up resistors between 1 kOhm and 2 kOhm must be used" (p.18); the input abs
max is a fixed -2.5 to 3.6 V whatever VDD is (p.5); minimum load impedance 12.8 ohm is listed as
an absolute maximum (p.5); the exposed pad may be grounded or left floating (p.27); HPRIGHT is
"headphone light channel" (p.4). JLC calls it class AB; TI does not say.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | LEFTINM | analog_in | in | -2.5 to 3.6 V abs max | left inverting input; the single-ended input goes here, through its blocking cap. Impedance matched to LEFTINP. Differential input impedance 37 k (at +4 dB) to 97 k (at -59.5 dB), Figure 33; CMRR -68 dB | p.4; p.5; p.6; p.13 |
| 2 | LEFTINP | analog_in | in | -2.5 to 3.6 V abs max | left non-inverting input; single-ended use: AC ground through a cap matched to LEFTINM's, its ground near the source | p.4; p.5 |
| 3 | GND | ground | - | 0 V | analog ground; join the common GND | p.4 |
| 4 | RIGHTINP | analog_in | in | -2.5 to 3.6 V abs max | right non-inverting input, as LEFTINP | p.4; p.5 |
| 5 | RIGHTINM | analog_in | in | -2.5 to 3.6 V abs max | right inverting input, as LEFTINM | p.4; p.5 |
| 6 | SD | logic_in | in | -0.3 to 7 V abs max | shutdown, active low, 5 V tolerant at any VDD. VIH 1.3 V min, VIL 0.35 V max; IIH 10 uA max. Low: 0.4 uA typ, 1 uA max, registers lost. Do not float | p.4; p.5; p.6; p.16 |
| 7 | SDA | logic_od | io | -0.3 to 7 V abs max | I2C data, 5 V tolerant; VIH 1.3 V, VIL 0.6 V; external pull-up to the bus (1 k to 2 k at a 5 V bus); 400 kHz | p.4; p.5; p.7; p.18 |
| 8 | SCL | logic_in | in | -0.3 to 7 V abs max | I2C clock, 5 V tolerant; as SDA | p.4; p.5; p.7 |
| 9 | GND | ground | - | 0 V | analog ground | p.4 |
| 10 | GND | ground | - | 0 V | analog ground | p.4 |
| 11 | HPRIGHT | analog_out | out | ground-centred, about 4.0 Vpp into 32 ohm at 3.6 V, 5.4 Vpp max at 5 V | right output straight to the jack's ring; no output cap; min load 12.8 ohm (abs max table); no output-pin voltage limit stated. 25 Mohm, 80 pF in Hi-Z | p.4; p.5; p.6; p.12 |
| 12 | VDD | power_in | in | -0.3 to 6 V abs max | analog supply, 2.5 to 5.5 V; its own 1 uF to GND 13 at the pin. IDD 4 mA typ, 6 mA max (both pins, SD high); 1.4 mA with both amps disabled; 25 uA in software shutdown | p.4; p.5; p.6 |
| 13 | GND | ground | - | 0 V | analog ground; the return for pin 12's cap | p.4 |
| 14 | HPLEFT | analog_out | out | as HPRIGHT | left output straight to the jack's tip | p.4; p.5; p.6 |
| 15 | CPVSS | power_out | out | about -VDD (not stated) | charge pump's negative rail; 1 uF to GND 19 or the plane, at least the flying cap's value; tie to 16 | p.4; p.25 |
| 16 | CPVSS | power_out | out | about -VDD (not stated) | as pin 15 | p.4 |
| 17 | CPN | passive | - | - | flying cap -, 1 uF to CPP; pump 300 to 500 kHz | p.4; p.6; p.25 |
| 18 | CPP | passive | - | - | flying cap +, 1 uF to CPN | p.4; p.25 |
| 19 | GND | ground | - | 0 V | charge-pump ground; the return for pin 20's cap | p.4; p.27 |
| 20 | VDD | power_in | in | -0.3 to 6 V abs max | charge-pump supply, 2.5 to 5.5 V; on the common VDD; its own 1 uF to GND 19 at the pin | p.4; p.5 |
| 21 | EP | passive | - | 0 V | exposed pad; solder it; ground it to the same GND as 3, 9, 10, 13, 19, or leave it floating | p.4; p.27 |
