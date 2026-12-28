# TLV76750DRVR — 5.0 V fixed, 1 A linear regulator, 2.5 V to 16 V input, enable

- datasheet: datasheet.pdf — Texas Instruments SLVSE84D, December 2017, revised July 2021
- package: WSON-6 (DRV), 2.00 mm x 2.00 mm, thermal pad
- supply pin: 6 (IN)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; pins checked against Figure 5-2 (DRV, fixed)
and Table 5-1 (p.3-4), limits against 6.1 and 6.3 (p.5).

The fixed version: pin 2 is SNS, not FB (the filed symbol names it FB/SNS). The input stops at
16 V recommended and 18 V absolute, so this part sits behind a pre-regulator on any rail above
that. Reverse current from OUT to IN is not limited inside and can damage the part (9.1.4 p.20):
the output must not be held up while the input collapses. Current limit is brickwall down to half
the output voltage, then folds back (8.3.3 p.16).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT | power_out | out | 5.0 V regulated; abs max -0.3 V to IN+0.3 V, 18 V at most | +-0.5 % at 25 C, +-1 % over 1 mA to 1 A and -40 to 125 C junction with IN at 3 V or more. 1 A rated. Output capacitor 1 uF min, 2.2 uF nominal, 220 uF max, ESR 2 to 500 mohm; 0.5 uF effective minimum for stability | Table 5-1 p.4; 6.1 p.5; 6.3 p.5; 6.5 p.6 |
| 2 | FB/SNS | analog_in | in | Abs max -0.3 V to IN+0.3 V, 18 V at most | SNS on this fixed part: connect to OUT, or to the load for remote sense. Do not float | Table 5-1 p.4; 6.1 p.5 |
| 3,5 | GND | ground | - | 0 V | Both ground pins must be grounded | Table 5-1 p.4 |
| 4 | EN | logic_in | in | Abs max -0.3 V to 18 V; operating 0 V to 16 V | High enables: 1.2 V min for high, 0.4 V max for low. Internal pull-up (400 nA typ), so it may float or tie to IN | Table 5-1 p.4; 6.1 p.5; 6.3 p.5; 6.5 p.6 |
| 6 | IN | power_in | in | Abs max -0.3 V to 18 V; operating 2.5 V to 16 V | Input capacitor 1 uF. UVLO rising 2.2 V typ, 2.4 V max. Quiescent 60 uA typ, 95 uA max (fixed); 1.5 mA ground current at 1 A | Table 5-1 p.4; 6.1 p.5; 6.3 p.5; 6.5 p.6 |
| 7 | EP | ground | - | 0 V | Thermal pad: ground or floating; a ground plane for heat | Table 5-1 p.4 |

## Absolute maximum ratings (6.1 p.5)

- VIN, VEN — -0.3 to 18 V
- VOUT, VSNS — -0.3 V to VIN + 0.3 V or 18 V, whichever is smaller
- Output current — internally limited
- TJ -50 to 150 C; Tstg -65 to 150 C
- ESD — HBM +-3000 V, CDM +-1000 V (6.2 p.5)

## Characteristics (6.5 p.6-7; TJ -40 to 125 C)

- Dropout at 1 A, IN 3 V or more, DRV: 0.9 V typ, 1.4 V max. Measured with the output 5 % low
- Current limit at 0.9 x VOUT: 1.1 A min, 1.6 A max. Short-circuit (VOUT 0 V), DRV: 150/250/350 mA
- Line regulation 0.02 %/V typ; load regulation 0.1 typ, 0.5 %/A max
- PSRR 70 dB at 120 Hz in the table (IN 3.3 V, OUT 1.8 V, 300 mA); 70 dB at 1 kHz, 46 dB at 1 MHz on p.1
- Noise 60 uVrms, 10 Hz to 100 kHz, at 0.8 V out
- Thermal shutdown 180 C typ, reset 160 C typ (p.7); recommended TJ -40 to 125 C (6.3 p.5)
- Thermal, DRV: RθJA 77.7 C/W, RθJC(top) 92.3 C/W, RθJB 40.8 C/W, RθJC(bot) 18.9 C/W, ψJT 4.3, ψJB 40.8 C/W (6.4 p.6)
- Soft-start 500 us typ (p.1); output pull-down 1.2 mA typ when disabled (6.5 p.6)
