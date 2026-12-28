# INA241A2IDGKR — bidirectional current-sense amplifier, 20 V/V, -5 V to 110 V common mode, enhanced PWM rejection

- datasheet: datasheet.pdf — Texas Instruments SBOSA30D, March 2022, revised December 2024
- package: VSSOP-8 (DGK), 3 mm x 4.9 mm
- supply pin: 6 (VS)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; pins checked against Figure 5-2 and Table 5-1
(p.2-3), limits against 6.1 and 6.3 (p.4). This is the A grade (offset 15 uV max), not the
automotive INA241A2QDRQ1 in SOIC.

VOUT = 20 x (IN+ - IN-) + (REF1 + REF2)/2 (Equation 1, p.17). The PWM rejection holds the output
for 1 us after each large common-mode edge and is "achieved up to a PWM frequency of 125kHz or
if common-mode transient edges are separated by a 3us interval or more" (7.3.1.1 p.16). On a node
that switches faster than that, the part leans on its AC CMRR alone: 104 dB at 100 kHz, 89 dB at
1 MHz (p.1). Pin 4 is named NC but is not a float: "Reserved. Connect to ground" (Table 5-1 p.2).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | IN- | analog_in | in | Abs max -20 V to 120 V common mode; 30 V max between pins 1 and 8; operating -5 V to 110 V | Negative input; load side of a high-side shunt. Bias current 25/35/45 uA per input, constant over common mode. Kelvin connection to the shunt | Table 5-1 p.2; 6.1 p.4; 6.3 p.4; 6.5 p.5; 8.4.1 p.24 |
| 2 | GND | ground | - | 0 V | Ground | Table 5-1 p.2 |
| 3 | REF2 | analog_in | in | Abs max GND-0.3 V to VS+0.3 V; operating 0 V to VS | Reference input; no difference between REF1 and REF2. Made to be tied straight to supply, ground or a low-impedance reference. Both on a bare resistor divider is not recommended for a single-ended output: buffer the divider | Table 5-1 p.3; 6.1 p.4; 6.5 p.5; 7.4.1 p.17; 7.4.3.4 p.20 |
| 4 | NC | ground | - | 0 V; abs max GND-0.3 V to VS+0.3 V | Reserved. Connect to ground | Table 5-1 p.2; 6.1 p.4 |
| 5 | OUT | analog_out | out | Swings from GND+0.02 V to VS-0.2 V; abs max GND-0.3 V to VS+0.3 V | Swing to VS: VS-0.07 V typ, VS-0.2 V limit; to ground 8 mV typ, 20 mV max; both with 10 kohm to GND, -40 to 125 C. Gain error is specified between GND+50 mV and VS-200 mV. 1 nF maximum capacitive load without an isolation resistor | Table 5-1 p.2; 6.1 p.4; 6.5 p.6 |
| 6 | VS | power_in | in | Abs max 22 V; operating 2.7 V to 20 V | 2.5 mA typ, 3 mA max at 25 C, 3.2 mA max over temperature. 0.1 uF bypass at the pin | Table 5-1 p.3; 6.1 p.4; 6.3 p.4; 6.5 p.7; 8.3.1 p.24 |
| 7 | REF1 | analog_in | in | Abs max GND-0.3 V to VS+0.3 V; operating 0 V to VS | Reference input, as REF2. One to VS and one to GND sets the output at VS/2 (divider accuracy +-0.002 % typ, +-0.005 % max on the A2) | Table 5-1 p.3; 6.1 p.4; 6.5 p.6; 7.4.3.2 p.19 |
| 8 | IN+ | analog_in | in | Abs max -20 V to 120 V common mode; 30 V max between pins 1 and 8; operating -5 V to 110 V | Positive input; bus side of a high-side shunt | Table 5-1 p.2; 6.1 p.4; 6.3 p.4 |

## Absolute maximum ratings (6.1 p.4)

- VS — 22 V
- IN+, IN- — differential -30 to 30 V; common mode -20 to 120 V
- REF1, REF2, NC, OUT — GND - 0.3 V to VS + 0.3 V
- TA -55 to 150 C; TJ 150 C; Tstg -65 to 150 C
- ESD — HBM +-2000 V, CDM +-1000 V (6.2 p.4)

## Characteristics (6.5 p.5-7; 25 C, VS 5 V, VCM 48 V, REF at VS/2 unless noted)

- Gain 20 V/V; gain error +-0.002 % typ, +-0.01 % max; drift +-0.05 typ, +-1 ppm/C max
- Offset, input-referred: +-3 uV typ, +-15 uV max (A2); drift +-30 typ, +-150 nV/C max
- CMRR 150 dB min, 166 dB typ, -5 V to 110 V, -40 to 125 C; 105 dB typ at 50 kHz
- Bandwidth 1.1 MHz, -3 dB, all gains; slew rate 8 V/us rising
- Settling, output 0.5 V to 4.5 V: 0.5 us to 5 %, 1 us to 1 %, 1.5 us to 0.5 %
- Overload recovery time: not stated as a figure (Figure 6-37 p.14 is a brownout recovery plot)
- Noise 49 nV/rtHz input-referred (A2)
- Thermal, DGK: RθJA 167.2 C/W, RθJC(top) 58.9 C/W, RθJB 88.9 C/W (6.4 p.4)
- Specified -40 to 125 C ambient
