# SMD1206B110TFT — Brightking 1206 resettable PTC fuse, 1.10 A hold, 2.20 A trip, 8 V

- datasheet: datasheet.pdf — Brightking SMD1206 Series PTC data sheet, 8 pp. (pcbparts' copy of LCSC's, C269119)
- package: 1206, 3.00-3.40 x 1.50-1.80 mm, height 0.30-1.25 mm (p.6 dimension table)
- supply pin: none
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against the Electrical
Characteristics table (p.1) and the Thermal Derating Chart (p.3).

At 23 C still air: Ihold 1.10 A, Itrip 2.20 A, Vmax 8 Vdc, Imax 100 A, Pd 0.8 W tripped,
trips within 0.10 s at 8.0 A; Rmin 0.040 ohm, R1max 0.210 ohm (one hour after a trip or a
260 C reflow). Recommended hold by ambient (p.3): -40 C 1.64, -20 C 1.46, 0 C 1.30, 23 C 1.10,
40 C 0.92, 50 C 0.83, 60 C 0.80, 70 C 0.65, 85 C 0.52 A. The sheet states trip current at
23 C only; a PPTC's trip current falls with ambient in about the same ratio as its hold (about
1.6 A at 60 C by that ratio, not stated). Surface reaches 125 C tripped. Operating -40 to 85 C.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 8 Vdc max, 100 A interrupt | non-polar | p.1 |
| 2 | 2 | passive | - | 8 Vdc max, 100 A interrupt | non-polar | p.1 |
