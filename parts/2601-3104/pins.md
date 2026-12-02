# 2601-3104 — WAGO 2601 series PCB terminal block, 4-pole, 3.5 mm, lever, Push-in CAGE CLAMP, 1.5 mm2

- datasheet: datasheet.pdf — WAGO data sheet for item 2601-3104 (JLC's copy; wago.com builds the PDF behind a human check and refused a fetch on 2026-12-01)
- package: through hole, 4 poles at 3.5 mm, two solder pins per pole in two rows 5.0 mm apart
- supply pin: none
- extracted: 2026-12-02

Each pole has two solder pins that are one piece of metal: 1 and 5, 2 and 6, 3 and 7, 4 and 8.
The filed symbol (JLC's, C20252915) draws all eight as separate pins, so a sheet ties each pair
to the same net.

The footprint is JLC's. Its pin positions match the datasheet (p.3: pin spacing 3.5 mm, two
pins per potential). Its holes are 1.5 mm where the datasheet asks for 1.2 (+0.1) mm for a
1 x 0.5 mm pin.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1, 5 | 1 | passive | - | 160 V max | pole 1; 160 V is the rating at overvoltage category III, pollution degree 3; rated current 10 A (UL), 17.5 A (IEC) | p.2, p.3 |
| 2, 6 | 2 | passive | - | as pole 1 | pole 2 | p.2, p.3 |
| 3, 7 | 3 | passive | - | as pole 1 | pole 3 | p.2, p.3 |
| 4, 8 | 4 | passive | - | as pole 1 | pole 4 | p.2, p.3 |

Voltage by rating class: 160 V at III/3 and III/2, 320 V at II/2 (rated impulse voltage 2.5 kV);
UL and CSA 300 V, 10 A, use groups B and D. Conductors: solid 0.14 to 1.5 mm2 (26 to 16 AWG),
solid pushed in without the lever 0.5 to 1.5 mm2 (20 to 16 AWG), fine-stranded 0.2 to 1.5 mm2
(24 to 16 AWG), with insulated ferrule 0.25 to 0.75 mm2; strip length 8 to 9 mm; the conductor
enters at 90 degrees to the board. Continuous operating temperature -60 to 105 C; processing
temperature -35 to 60 C. Solder pin length 3.6 mm.
