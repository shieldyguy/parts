# BAT54S — 30 V, 200 mA Schottky pair in series, SOT-23 (Hongjiacheng)

- datasheet: ../BAT54A/datasheet.pdf — Zhuhai Hongjiacheng BAT54 thru BAT54S, Rev 2.0 (the family sheet)
- package: SOT-23, 3 pins. Function Diagram p.1, the BAT54S box: pin 1 is the first diode's anode,
  pin 3 the midpoint (first cathode, second anode), pin 2 the second diode's cathode. Marking KL4.
  The filed symbol (C7420333) draws the same; its pin NAMES (K1, K2, A) are the common-anode
  part's and are wrong, the drawing and this sheet are right.
- extracted: 2026-12-07

Drafted by Claude from the datasheet, 2026-12-07; the diagram read at 600 dpi.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A1 | passive | - | 30 V max reverse (VRRM) | anode of the first diode; as a rail clamp, to ground | FD p.1; MR p.1 |
| 2 | K2 | passive | - | 30 V max reverse (VRRM) | cathode of the second diode; as a rail clamp, to the positive rail | FD p.1; MR p.1 |
| 3 | MID | passive | - | - | cathode of the first, anode of the second; as a rail clamp, the protected node. IF(AV) 200 mA, IFSM 600 mA (8.3 ms); VF max 400 mV at 10 mA, 1.0 V at 100 mA | FD p.1; MR p.1; EC p.2 |
