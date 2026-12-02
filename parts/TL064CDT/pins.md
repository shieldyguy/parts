# TL064CDT — ST quad low-power JFET op amp

- datasheet: datasheet.pdf — STMicroelectronics "TL064 Low power JFET quad operational amplifier", Doc ID 2295 Rev 3, January 2013 (17 pages; ST's own document, fetched 2026-11-30 from the pcbparts.dev mirror of LCSC's copy for C6959). Our part is the TL064C column (TL064CD/DT, marking 064C, 0 to +70 °C; order codes p.15).
- package: SOIC-14 (ST calls it SO-14, the "D" package; outline p.14) — matches the filed footprint SOIC-14_L8.7-W3.9-P1.27-LS6.0-BL
- supply pin: 4 (VCC+)
- extracted: 2026-11-30
- Same pinout as a TL074 (p.1: VCC+ on 4, VCC- on 11). Four of the TL062's amplifier: 200 µA each, 1 MHz, 3.5 V/µs, 42 nV/√Hz. All voltages in the absolute maximum table are from the midpoint of the two supplies (note 1 p.4).
- Not in the datasheet: an output current or short-circuit current figure (only Figure 4's swing against load); what the output does when an input is taken below the common-mode range (no phase-reversal statement either way).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1OUT | analog_out | out | 20 Vpp min, 27 Vpp typ (±10 V min, ±13.5 V typ) at RL 10 kΩ, VCC ±15 V; falls with a heavier load (Figure 4) | short circuit to ground or either supply: infinite duration, within the 680 mW dissipation rating | Table 3 p.6 (Vopp); Figure 4 p.8; Table 1 p.4 and its note 6 |
| 2 | 1IN- | analog_in | in | abs max ±15 V and never beyond the supply; differential to 1IN+ abs max ±30 V; common-mode range ±11 V min (typ -12 to +15 V) at VCC ±15 V, i.e. to within about 3 V of VCC- typ, 4 V guaranteed | inverting input; bias current 30 pA typ, 400 pA max at 25 °C, 10 nA max over temperature | Table 1 p.4 (Vi, Vid, note 2); Table 3 p.6 (Vicm, Iib) |
| 3 | 1IN+ | analog_in | in | same as pin 2 | non-inverting input | Table 1 p.4; Table 3 p.6 |
| 4 | VCC+ | power_in | in | abs max ±18 V (36 V across VCC+ and VCC-); operating 6 to 36 V total | positive supply; supply current 200 µA typ, 250 µA max per amplifier at 25 °C, no load (0.8 mA typ, 1.0 mA max for the package) | Table 1 p.4; Table 2 p.5; Table 3 p.6 (ICC) |
| 5 | 2IN+ | analog_in | in | same as pin 3 — second amplifier | non-inverting input | Table 1 p.4; Table 3 p.6 |
| 6 | 2IN- | analog_in | in | same as pin 2 — second amplifier | inverting input | Table 1 p.4; Table 3 p.6 |
| 7 | 2OUT | analog_out | out | same as pin 1 — second amplifier | | Table 3 p.6; Figure 4 p.8; Table 1 p.4 |
| 8 | 3OUT | analog_out | out | same as pin 1 — third amplifier | | Table 3 p.6; Figure 4 p.8; Table 1 p.4 |
| 9 | 3IN- | analog_in | in | same as pin 2 — third amplifier | inverting input | Table 1 p.4; Table 3 p.6 |
| 10 | 3IN+ | analog_in | in | same as pin 3 — third amplifier | non-inverting input | Table 1 p.4; Table 3 p.6 |
| 11 | VCC- | power_in | in | abs max ±18 V (36 V across VCC+ and VCC-); operating 6 to 36 V total | negative supply | Table 1 p.4; Table 2 p.5 |
| 12 | 4IN+ | analog_in | in | same as pin 3 — fourth amplifier | non-inverting input | Table 1 p.4; Table 3 p.6 |
| 13 | 4IN- | analog_in | in | same as pin 2 — fourth amplifier | inverting input | Table 1 p.4; Table 3 p.6 |
| 14 | 4OUT | analog_out | out | same as pin 1 — fourth amplifier | | Table 3 p.6; Figure 4 p.8; Table 1 p.4 |
