# TL062CDT — ST dual low-power JFET op amp

- datasheet: datasheet.pdf — STMicroelectronics "TL062, TL062A, TL062B Low-power JFET dual operational amplifiers", Doc ID 2294 Rev 4, September 2012 (15 pages; ST's own document, fetched 2026-11-30 from the pcbparts.dev mirror of LCSC's copy for C6956). Our part is the TL062C column (TL062CD/CDT, marking 062C, 0 to +70 °C; order codes p.14).
- package: SOIC-8 (ST calls it SO-8, the "D" package; outline p.13) — matches the filed footprint SOIC-8_L4.9-W3.9-P1.27-LS6.0-BL
- supply pin: 8 (VCC+)
- extracted: 2026-11-30
- Same pinout as the TL072CDT (p.1). Against it: 200 µA a half instead of 1.4 mA, 1 MHz instead of 4, 3.5 V/µs instead of 16, 42 nV/√Hz instead of 15, and a much weaker output (Figure 4 p.7). All voltages in the absolute maximum table are from the midpoint of the two supplies (note 1 p.3).
- Not in the datasheet: an output current or short-circuit current figure (only Figure 4's swing against load); the output swing at any supply other than ±15 V except Figure 2 (RL 10 kΩ); what the output does when an input is taken below the common-mode range (no phase-reversal statement either way).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT1 | analog_out | out | 20 Vpp min, 27 Vpp typ (±10 V min, ±13.5 V typ) at RL 10 kΩ, VCC ±15 V; into less it falls: about 20 Vpp at 1 kΩ, 11 Vpp at 400 Ω, 7 Vpp at 200 Ω, 4 Vpp at 100 Ω (typ, read from the curve) | short circuit to ground or either supply: infinite duration, within the 680 mW dissipation rating. The curve works out to roughly 10 to 17 mA peak: do not ask it for more than a few mA and expect full swing | Table 3 p.4 (Vopp); Figure 4 p.7; Table 1 p.3 and its note 4 |
| 2 | IN1- | analog_in | in | abs max ±15 V and never beyond the supply (so within VCC- to VCC+ on ±12 V); differential to IN1+ abs max ±30 V; common-mode range ±11.5 V min (typ -12 to +15 V) at VCC ±15 V, i.e. to within about 3 V of VCC- typ, 3.5 V guaranteed | inverting input; bias current 30 pA typ, 400 pA max at 25 °C, 10 nA max over temperature | Table 1 p.3 (Vi, Vid, note 2); Table 3 p.4 (Vicm, Iib) |
| 3 | IN1+ | analog_in | in | same as pin 2 | non-inverting input | Table 1 p.3; Table 3 p.4 |
| 4 | VCC- | power_in | in | abs max ±18 V (36 V across VCC+ and VCC-); operating 6 to 36 V total | negative supply | Table 1 p.3; Table 2 p.3 |
| 5 | IN2+ | analog_in | in | same as pin 3 — second amplifier | non-inverting input | Table 1 p.3; Table 3 p.4 |
| 6 | IN2- | analog_in | in | same as pin 2 — second amplifier | inverting input | Table 1 p.3; Table 3 p.4 |
| 7 | OUT2 | analog_out | out | same as pin 1 — second amplifier | | Table 3 p.4; Figure 4 p.7; Table 1 p.3 |
| 8 | VCC+ | power_in | in | abs max ±18 V (36 V across VCC+ and VCC-); operating 6 to 36 V total | positive supply; supply current 200 µA typ, 250 µA max per amplifier at 25 °C, no load (400 µA typ, 500 µA max for the package); about 190 µA per amplifier at ±12 V (Figure 8) | Table 1 p.3; Table 2 p.3; Table 3 p.4 (ICC); Figure 8 p.8 |
