# BAT54 — 30 V, 200 mA single Schottky, SOT-23 (Hongjiacheng)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng BAT54 thru BAT54S, Rev 2.0 (LCSC copy, C22466368)
- package: SOT-23, 3 pins. Function Diagram p.1, the BAT54 box: pin 1 anode, pin 3 cathode, pin 2
  not connected. Marking KL1. The filed symbol (C22466368) names pin 1 A and pin 3 K.
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Sources: "MR p.1" = Maximum Ratings table p.1; "EC p.2" = Electrical Characteristics table p.2;
"FD p.1" = Function Diagram p.1; "Fig.2 p.2" = Typical Reverse Characteristics.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A | passive | - | 30 V max reverse to the cathode (VRRM, VDC) | IF(AV) 200 mA, IFSM 600 mA (8.3 ms half sine). VF max 240 mV at 0.1 mA, 320 mV at 1 mA, 400 mV at 10 mA, 1.0 V at 100 mA | FD p.1; MR p.1; EC p.2 |
| 3 | K | passive | - | 30 V max reverse (VRRM) | IR 2 uA max at VR 25 V, 25 C; roughly 100x that at 100 C (Fig.2); CT 10 pF max at 1 V | FD p.1; EC p.2; Fig.2 p.2 |
| 2 | NC | nc | - | - | not connected inside the package | FD p.1 |

PD 200 mW for the package, RθJA 500 C/W, Tj 125 C max, storage -55 to +150 C (MR p.1).
