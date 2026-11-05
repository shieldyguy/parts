# TPS5430DDAR — TI 3 A, 5.5 to 36 V input, 500 kHz step-down converter (SWIFT), SO PowerPAD

- datasheet: datasheet.pdf — TI SLVS632H, January 2006, revised April 2016
- package: ESOP-8 (8-pin SOIC with thermal pad, DDA)
- supply pin: 7 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | BOOT | passive | out | VIN+10 | bootstrap for the high-side gate drive, 0.01 uF low-ESR from BOOT to PH; rated as BOOT-PH -0.3 to 10 V (rides on PH, so its absolute top is about VIN+10) | §5 Pin Functions p.3; §6.1 Abs. Max. p.4 |
| 2,3 | NC | nc | - | - | not connected internally | §5 Pin Functions p.3 |
| 4 | VSENSE | analog_in | in | -0.3 to 3 | feedback to the output divider; VREF 1.221 V (1.196-1.245 V over load) | §5 Pin Functions p.3; §6.1 p.4; §6.5 p.5-6 |
| 5 | ENA | logic_in | in | -0.3 to 7 | on/off; below 0.5 V stops switching, float to enable; start threshold 1.3 V, hysteresis 450 mV; shutdown IQ 50 uA max | §5 Pin Functions p.3; §6.1 p.4; §6.5 p.6 |
| 6 | GND | ground | - | 0 V (reference) | ground, connect to PowerPAD | §5 Pin Functions p.3 |
| 7 | VIN | power_in | in | -0.3 to 40 | input supply, 5.5 to 36 V operating; UVLO start 5.5 V max; note 3: near 40 V the PH pin may exceed its rating | §5 Pin Functions p.3; §6.1 p.4; §6.3 p.4; §6.5 p.5 |
| 8 | PH | power_out | out | -0.6 to VIN | switch node, source of the high-side FET, to inductor and catch diode; abs max -0.6 to 40 V steady state, -1.2 V for under 10 ns; current internally limited, 4-6 A; rDS(on) 230 mohm max; 500 kHz | §5 Pin Functions p.3; §6.1 p.4; §6.5 p.6 |
| 9 | PowerPAD | ground | - | 0 V (reference) | exposed pad; GND pin must be connected to it | §5 Pin Functions p.3 |
