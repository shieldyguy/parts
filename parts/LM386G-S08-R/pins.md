# LM386G-S08-R — UTC low-voltage audio power amplifier

- datasheet: datasheet.pdf — UTC QW-R107-007, Rev. K, 2019
- package: SOP-8
- supply pin: 6 (VCC)
- extracted: 2026-09-09

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 6 | VCC | power_in | in | 15 V abs max | operating 4-12 V; IQ 4 mA typ / 8 mA max at VS=6V, VIN=0 | §ABSOLUTE MAXIMUM RATINGS p.3, §ELECTRICAL CHARACTERISTICS p.3 |
| 4 | GND | ground | - | - | reference for both inputs and internal bias network | §BLOCK DIAGRAM p.2 |
| 2 | -INPUT | analog_in | in | ±0.4 V abs max | 50k internal to GND; RIN 50k typ; IBIAS 250 nA typ (VS=6V, pin open); ground-referenced | §ABSOLUTE MAXIMUM RATINGS p.3, §BLOCK DIAGRAM p.2, §ELECTRICAL CHARACTERISTICS p.3 |
| 3 | +INPUT | analog_in | in | ±0.4 V abs max | 50k internal to GND; RIN 50k typ; IBIAS 250 nA typ (VS=6V, pin open); ground-referenced | §ABSOLUTE MAXIMUM RATINGS p.3, §BLOCK DIAGRAM p.2, §ELECTRICAL CHARACTERISTICS p.3 |
| 5 | OUTPUT | analog_out | out | 0 to VCC | self-centering, biases to ~VCC/2 quiescent; 500 mW typ / 700 mW max into 8 ohm at VS=9V, THD=10%; 250 mW typ / 325 mW max into 8 ohm at VS=6V, THD=10% | §BLOCK DIAGRAM p.2, §ELECTRICAL CHARACTERISTICS p.3 |
| 1,8 | GAIN | passive | - | - | pins 1/8 open: gain 20 (26 dB) typ, set by internal 1.35k+150 series resistor; cap pin1-pin8 bypasses that resistor: gain 200 (46 dB) typ; series R+C sets any gain 20-200; internal 15k feedback resistors also land here | §APPLICATION NOTES p.4, §BLOCK DIAGRAM p.2, §ELECTRICAL CHARACTERISTICS p.3 |
| 7 | BYPASS | passive | - | - | internal 15k to the half-supply bias/gain node; 10uF to GND here raises power-supply rejection to 50 dB typ (VS=6V, f=1kHz, pin1/8 open, referred to output); left open, ripple rejection is not improved | §BLOCK DIAGRAM p.2, §ELECTRICAL CHARACTERISTICS p.3, §APPLICATION NOTES p.4 |
