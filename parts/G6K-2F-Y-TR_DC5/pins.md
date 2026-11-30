# G6K-2F-Y-TR DC5 — Omron G6K surface-mount signal relay, DPDT, 5 VDC coil, single-side stable

- datasheet: datasheet.pdf — Omron "G6K Surface Mounting Relay" (10 pages; LCSC's copy for C47190). The -Y is the 3.2 mm coil-to-contact terminal arrangement, the F the outside-L terminals, TR the tape packing (p.1, p.2).
- package: SMD gull-wing, 10 x 6.5 x 5.2 mm, 8 terminals — matches the filed footprint RELAY-SMD_G6K-2F-X-XX (mounting dimensions of the G6K-2F-Y, p.6)
- supply pin: none (coil 1 +, 8 -)
- extracted: 2026-11-30

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | COIL + | passive | in | 5 V rated; 7.5 V max (150 %), a figure for an instant, not continuous | 21.1 mA, 237 Ω ±10 % at 23 C; must operate 80 % max (4.0 V), must release 10 % min (0.5 V). Polarised coil: + here ("check carefully the coil polarity"). About 100 mW. Operate 3 ms max, release 3 ms max, both initial values at 23 C; the datasheet does not say how a coil clamp changes the release time and gives no coil inductance | p.3 (Ratings, Characteristics, notes 1 to 3); p.6 (Terminal Arrangement, G6K-2F-Y) |
| 2 | NC, pole 1 | passive | - | 60 VDC max switching voltage (125 VAC) | closed to pin 3 with the coil off. Contact: rated load 1 A at 30 VDC or 0.3 A at 125 VAC, resistive; max switching current 1 A; carry current 2 A | p.3 (Contacts); p.6 |
| 3 | COM, pole 1 | passive | - | as pin 2 | contact resistance 100 mΩ max (measured at 10 mA, 1 VDC); minimum load 10 µA at 10 mVDC (failure rate P level); bifurcated crossbar, Ag with Au-alloy contact | p.3 (Contacts, Characteristics, notes *1, *3); p.6 |
| 4 | NO, pole 1 | passive | - | as pin 2 | closed to pin 3 with the coil on | p.3; p.6 |
| 5 | NO, pole 2 | passive | - | as pin 2 | closed to pin 6 with the coil on | p.3; p.6 |
| 6 | COM, pole 2 | passive | - | as pin 2 | as pin 3 | p.3; p.6 |
| 7 | NC, pole 2 | passive | - | as pin 2 | closed to pin 6 with the coil off | p.3; p.6 |
| 8 | COIL - | passive | in | as pin 1 | | p.3; p.6 |

Other figures (p.3): between coil and contacts 1,500 VAC for 1 min, between contacts of the same polarity 750 VAC, of different polarity 1,000 VAC; insulation 1,000 MΩ min at 500 VDC; 50 million mechanical operations, 100,000 at rated load; ambient -40 to 70 C. The NC and NO sides are read from the internal-connection drawing on p.6 (the arms drawn resting toward 2 and 7); the drawing prints no NO/NC words. Not in the datasheet: coil inductance, release time with a diode or Zener across the coil, capacitance across open contacts, bounce time as a limit (p.5 has distribution curves only).
