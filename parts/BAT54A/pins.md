# BAT54A — 30 V, 200 mA Schottky pair, common anode, SOT-23 (Hongjiacheng)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng BAT54 thru BAT54S, Rev 2.0 (LCSC copy, C7502690)
- package: SOT-23, 3 pins. Function Diagram p.1, the BAT54A box: pin 3 is the common anode, pins 1
  and 2 are the two cathodes. Marking KL2. The filed symbol (C7502690) draws the same.
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Sources: "MR p.1" = Maximum Ratings table p.1; "EC p.2" = Electrical Characteristics table p.2;
"FD p.1" = Function Diagram p.1; "Fig.2 p.2" = Typical Reverse Characteristics.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 3 | A | passive | - | 30 V max reverse to either cathode (VRRM, VDC) | common anode of both diodes. IF(AV) 200 mA, IFSM 600 mA (8.3 ms half sine) | FD p.1; MR p.1 |
| 1 | K1 | passive | - | 30 V max reverse (VRRM) | VF max 240 mV at 0.1 mA, 320 mV at 1 mA, 400 mV at 10 mA, 1.0 V at 100 mA; IR 2 uA max at VR 25 V, 25 C; roughly 100x that at 100 C (Fig.2); CT 10 pF max at 1 V | FD p.1; EC p.2; Fig.2 p.2 |
| 2 | K2 | passive | - | 30 V max reverse (VRRM) | the second diode, same figures as K1 | FD p.1; EC p.2 |

PD 200 mW for the package, RθJA 500 C/W, Tj 125 C max, storage -55 to +150 C (MR p.1).
