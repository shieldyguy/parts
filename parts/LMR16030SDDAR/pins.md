# LMR16030SDDAR — 4.3 V–60 V input, 3 A non-synchronous buck, adjustable, external soft-start

- datasheet: datasheet.pdf — Texas Instruments SNVSAH9B, Rev. B, December 2015, revised March 2021
- package: SOIC-8_L4.9-W3.9-P1.27-LS6.0-BL-EP2.3 — the filed name. TI calls this same body
  HSOIC-8 (DDA), or "PowerPAD SOIC", and numbers its exposed pad as pin 9. One body under two
  names: the DDA0008B outline gives 5.0/4.8 mm body length (4.9 nominal), 4.0/3.8 mm body width
  (3.9 nominal), 6.2/5.8 mm lead span (6.0 nominal) and 6X 1.27 mm pitch, matching the filed
  L4.9-W3.9-LS6.0-P1.27 on every dimension, and note 5 registers the outline as JEDEC MS-012 —
  the SOIC-8 registration. The front-page device table gives the same 4.89 mm x 3.90 mm. The
  filed footprint is the right package for this part, and pin 9 is the pad in both spellings.
  (§12 p.28, Package Outline sheet DDA0008B, drawing 4214849/B 09/2025; device table p.1)
  The thermal land is the one dimension that does not match, which is a land-pattern question
  rather than a pin-numbering one: the filed land is 2.29 mm square, while the package's exposed
  pad is 2.8–3.4 mm x 2.11–2.71 mm and TI's example layout opens the mask 3.4 mm x 2.71 mm over
  4.9 mm x 2.95 mm of metal. The filed land is undersized on both axes. That costs heat path, not
  correctness, and it is worth a look before fab on a part making 12 V at 3 A. Not repaired here:
  the footprint is EasyEDA's and gets replaced whole or not at all.
- supply pin: 2 (VIN)
- extracted: 2026-09-15

The S suffix is the soft-start version, so pin 6 is SS. The P version puts PGOOD on pin 6 and
starts on a fixed internal 4 ms ramp instead; the two are not interchangeable on a board that
uses pin 6. Table 5-1 p.3 prints both functions on the one pin-6 row, so read the suffix, not the
row. Non-synchronous: a catch Schottky from SW to GND carries the off-time current and is
required. Internally compensated, so there is no COMP pin.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | BOOT | power_in | in | Abs max -0.3 V to 71 V; recommended ≤66 V | Referenced to GND in the limit cell; the separate ceiling is 6.5 V from BOOT to SW, which is what the cap sees. 0.1 µF X7R/X5R rated 16 V or better, BOOT to SW. An internal low-side FET pulls SW down to refresh it when BOOT-SW falls below 3.2 V | Table 5-1 p.3; §6.1 p.4; §6.3 p.4; §7.3.4 p.12; §8.2.2.8 p.22 |
| 2 | VIN | power_in | in | Abs max -0.3 V to 65 V; recommended 4.3 V to 60 V | UVLO rises at 3.8/4.0/4.2 V with 285 mV hysteresis. Shutdown current 3.0 µA max, non-switching quiescent 40 µA typ. 4.7–10 µF X5R/X7R plus 0.1 µF at the pin, rated about twice the maximum input | Table 5-1 p.3; §6.1 p.4; §6.3 p.4; §6.5 p.5; §8.2.2.7 p.22 |
| 3 | EN | analog_in | in | Abs max -0.3 V to 65 V; recommended 0 V to 60 V | Threshold 1.05/1.20/1.38 V — 1.38 V is the number a UVLO divider must clear, 1.05 V the one it must stay above. Internal 1 µA pull-up, so floating enables; tie to VIN or divide down from it. Above threshold a further 3.6 µA flows out of the pin, which is what sets divider hysteresis | Table 5-1 p.3; §6.1 p.4; §6.3 p.4; §6.5 p.5; §7.3.6 p.13 |
| 4 | RT/SYNC | analog_in | in | Abs max -0.3 V to 3.6 V; recommended 0 V to 3.3 V | Must not float and must not be shorted to ground. RT(kΩ) = 42904 × fSW(kHz)^-1.088, so 49.9 k gives 500 kHz. 200 kHz–2.5 MHz by resistor, 250 kHz–2.3 MHz when synced; sync high threshold 1.7 V min | Table 5-1 p.3; §6.1 p.4; §6.3 p.4; §7.3.8 p.14 (Eq. 5); §6.6 p.7 |
| 5 | FB | analog_in | in | Abs max -0.3 V to 7 V; recommended 0 V to 5 V | Regulates to 0.750 V: 0.746–0.754 V at 25 °C, 0.735–0.765 V over -40 to 125 °C. RFBT = (VOUT - 0.75)/0.75 × RFBB, with RFBB 10 k to 100 k. Do not short to ground in operation | Table 5-1 p.3; §6.1 p.4; §6.3 p.4; §6.5 p.6; §7.3.5 p.13 (Eq. 1); §8.2.2.2 p.20 (Eq. 7) |
| 6 | SS | analog_in | in | Abs max -0.3 V to 5 V; recommended 0 V to 3 V | Soft-start on this suffix. CSS to GND, charged by 3 µA: tSS(ms) = CSS(nF) × 0.75 / 3, so 47 nF gives 11.75 ms. Resets when the part is disabled or in thermal shutdown | Table 5-1 p.3; §6.1 p.4; §6.3 p.4; §6.5 p.5; §7.3.7 p.14 (Eq. 4) |
| 7 | GND | ground | - | 0 V | System ground | Table 5-1 p.3 |
| 8 | SW | power_out | out | Abs max -3 V to 65 V; recommended -1 V to 60 V | Switch node, internally the high-side MOSFET's source. Inductor here, catch-diode cathode here. The negative rating is the diode's forward drop during off-time, so the diode choice sets how close this gets to -1 V. High-side peak current limit 3.80/4.75/5.70 A, and the inductor must not saturate below the 5.70 A maximum | Table 5-1 p.3; §6.1 p.4; §6.3 p.4; §6.5 p.6; §8.2.2.4 p.20 |
| 9 | EP | ground | - | 0 V | Thermal pad, numbered 9 in this package by Table 5-1 and by the outline drawing's bottom view. Electrically ground, not a float: "Must be connected to ground plane on PCB", and the layout guidance grounds the input and output caps to the GND pin and this pad together | Table 5-1 p.3; §10.1 p.26; Package Outline sheet DDA0008B |

## Absolute maximum ratings

Over -40 to 125 °C junction unless noted. Stress ratings: operation is not implied at them.

- VIN and EN to GND — -0.3 V to 65 V — §6.1 p.4
- BOOT to GND — -0.3 V to 71 V — §6.1 p.4
- BOOT to SW — 6.5 V maximum — §6.1 p.4
- SW to GND — -3 V to 65 V — §6.1 p.4
- FB to GND — -0.3 V to 7 V — §6.1 p.4
- SS to GND — -0.3 V to 5 V — §6.1 p.4
- RT/SYNC to GND — -0.3 V to 3.6 V — §6.1 p.4
- PGOOD to GND — -0.3 V to 7 V, the P variant only; pin 6 is SS here — §6.1 p.4
- TJ junction — -40 to 150 °C, against a 125 °C recommended ceiling — §6.1 p.4, §6.3 p.4
- Tstg storage — -65 to 150 °C — §6.1 p.4
- ESD, human-body model ±2000 V and charged-device model ±500 V — §6.2 p.4

Thermal shutdown is 170 °C typical with 12 °C hysteresis, above the 150 °C absolute maximum
junction rating, so the rating binds first (§6.5 p.6). RθJA is 42.5 °C/W on TI's test board
(§6.4 p.5).

## The 24 V to 12 V, 3 A rail on this board

Arithmetic against the cited numbers above, for the netlist review.

- VIN at 24 V sits well inside the 65 V absolute maximum and the 60 V recommended ceiling.
- SW tops out at the input, 24 V, against 65 V absolute and 60 V recommended. Its floor is one
  catch-diode drop below ground: the filed SS56B is 0.70 V maximum forward at 5 A, so about
  -0.7 V, inside both the -3 V absolute rating and the -1 V recommended one.
- The SS56B suits the job on the datasheet's own rules. TI asks for a breakdown 25% above the
  maximum input — 30 V for a 24 V rail — and calls a 3 A rating a good starting point; the
  SS56B is 60 V and 5.0 A average. At roughly 50% duty the diode carries about (1-D) x IOUT,
  near 1.5 A. (§8.2.2.6 p.22; SS56B envelope, §Maximum Ratings p.1)
- BOOT rides on SW, so it reaches about 30 V to ground here, against 71 V. The cap across
  BOOT-SW is the part that sees the 6.5 V limit.
- EN may be tied to the 24 V rail directly: 24 V is inside the 65 V absolute maximum and the
  60 V recommended maximum. A divider from 24 V has to clear 1.38 V worst case to start.
- FB regulates to 0.750 V, so 12 V needs RFBT/RFBB = (12 - 0.75)/0.75 = 15.0.
- Headroom at full load is the number to watch: the high-side peak current limit is 3.80 A
  minimum. A 3 A load leaves 0.8 A for half the inductor ripple, so ripple above about 1.6 A
  peak-to-peak can trip the limit on a worst-case part before the load does.
