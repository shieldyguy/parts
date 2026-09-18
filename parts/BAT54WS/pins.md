# BAT54WS — 30 V, 200 mA single Schottky, SOD-323 (Hongjiacheng)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng BAT54WS, Rev 2.1 (LCSC copy, C7502694)
- package: SOD-323, 2 terminals. The datasheet numbers neither terminal: the Function Diagram (p.1)
  draws the diode with a cathode band, marking L9. The filed symbol (C7502694) numbers pin 1 = K and
  pin 2 = A, and the footprint puts pad 1 at the band end; pin 1 = cathode rests on that.
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Sources: "MR p.1" = Maximum Ratings table p.1; "EC p.2" = Electrical Characteristics table p.2;
"FD p.1" = Function Diagram p.1; "Fig.2 p.2" = Typical Reverse Characteristics.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 30 V max reverse (VRRM, VDC) | IR 2 uA max at VR 25 V, 25 C; about 100x that at 100 C (Fig.2); CT 10 pF max at 1 V; trr 6 ns max | FD p.1; MR p.1; EC p.2; Fig.2 p.2 |
| 2 | A | passive | - | 30 V max reverse to the cathode (VRRM) | IF(AV) 200 mA, IFRM 300 mA, IFSM 600 mA (8.3 ms half sine). VF max 240 mV at 0.1 mA, 320 mV at 1 mA, 400 mV at 10 mA, 500 mV at 30 mA, 1.0 V at 100 mA | MR p.1; EC p.2 |

PD 230 mW, RθJA 500 C/W, Tj -55 to +125 C, storage -55 to +150 C (MR p.1).
