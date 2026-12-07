# SRV05-4 — Hongjiacheng four-line 5 V ESD array with a rail clamp, SOT-23-6L

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng SRV05-4, Rev 2.2 (pcbparts.dev copy of the LCSC PDF)
- package: SOT-23-6L. Pin numbers are the Function Diagram, p.1: 1, 3, 4, 6 are four separate
  I/O lines, 2 is ground, 5 is the rail (the Zener's cathode, the top of every steering diode).
  NOT the USBLC6-2SC6's flow-through: there 1/6 and 3/4 are one line each inside the package;
  here they are four lines, nothing joins them. A data line lands on one pin and runs past it.
- supply pin: 5 (the rail, VBUS in a USB port)
- extracted: 2026-12-04

Drafted by Claude from the datasheet, 2026-12-04.

Not a load and not a source: each I/O is a steering-diode pair to pin 5 and from pin 2, and
pin 5 to pin 2 is the Zener. A line is held between GND - VF and rail + VF on a strike.
Sources: "DS p.1" = Function Diagram and Maximum Ratings; "DS p.2" = Electrical
Characteristics table and Fig.4.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 5 | VBUS | power_in | in | 0 to 5.0 V working | VRWM 5.0 V max (IR 5 uA max there); VBR 6.0 V min at 1 mA; above 5.0 V the leakage is not stated (a 5.5 V USB-C VBUS sits 0.5 V under VBR min) | DS p.2 |
| 2 | GND | ground | - | 0 V reference | | DS p.1 |
| 1 | IO1 | logic_io | io | -VF to rail+VF working | steering diodes, VF 1.0 V max at 10 mA; 1.0 pF typ to GND, 0.5 pF typ line to line (no max given); clamps 15 V max at 4 A 8/20 us, about 7 V at 1 A (Fig.4); IEC 61000-4-2 +/-30 kV contact and air | DS p.1, p.2 |
| 3 | IO2 | logic_io | io | same as IO1 | a separate line | DS p.1, p.2 |
| 4 | IO3 | logic_io | io | same as IO1 | a separate line | DS p.1, p.2 |
| 6 | IO4 | logic_io | io | same as IO1 | a separate line | DS p.1, p.2 |
