# CD4052BM96 — TI CMOS differential 4-channel analog multiplexer/demultiplexer

- datasheet: datasheet.pdf — TI SCHS047G, August 1998, revised October 2003
- package: SOIC-16 (M)
- supply pin: 16 (VDD), 7 (VEE)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.
Note: the p.2 pinout heading for the CD4052B lists PDIP, CDIP, SOP, TSSOP and omits SOIC (the CD4051B heading includes it); the M (SOIC) part is taken to share that pinout, which the filed symbol matches.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2,4,5 | Y0,Y2,Y3,Y1 | passive | io | (VEE) to (VDD) | Y channel in/out (pin 1 = 0Y, 5 = 1Y, 2 = 2Y, 4 = 3Y); analog signal must stay between VEE and VDD; rON 240 ohm max at VDD 15 V; off leakage ±100 nA max at 18 V; DC current any one input ±10 mA | Pinouts p.2; Abs. Max. Ratings p.5; Elec. Spec. p.5 |
| 3 | COM Y | passive | io | (VEE) to (VDD) | common Y out/in | Pinouts p.2; Elec. Spec. p.5 |
| 6 | INH | logic_in | in | -0.5 to VDD+0.5 | inhibit, H = all channels off; DC input current ±10 mA; logic referenced to VSS; VIL 1.5 V max at VDD 5 V | Pinouts p.2; Truth table p.4; Abs. Max. Ratings p.5; Elec. Spec. p.6 |
| 7 | VEE | power_in | in | VDD-20 to 0 | negative analog supply, VEE to VSS or below; VDD-VEE 20 V max (supply V+ to V- -0.5 to 20 V) | Pinouts p.2; Abs. Max. Ratings p.5 |
| 8 | VSS | ground | - | 0 V (reference) | digital ground; abs max voltages referenced to VSS | Pinouts p.2; Abs. Max. Ratings p.5 |
| 9,10 | B,A | logic_in | in | -0.5 to VDD+0.5 | binary channel select (B = pin 9, A = pin 10); DC input current ±10 mA | Pinouts p.2; Truth table p.4; Abs. Max. Ratings p.5 |
| 11,12,14,15 | X3,X0,X1,X2 | passive | io | (VEE) to (VDD) | X channel in/out (pin 12 = 0X, 14 = 1X, 15 = 2X, 11 = 3X) | Pinouts p.2; Elec. Spec. p.5 |
| 13 | COM X | passive | io | (VEE) to (VDD) | common X out/in | Pinouts p.2; Elec. Spec. p.5 |
| 16 | VDD | power_in | in | -0.5 to 20 | positive supply, referenced to VSS; 3 to 20 V operating (VDD-VSS); IDD 5 uA max at 5 V, 25 °C | Pinouts p.2; Abs. Max. Ratings p.5; Elec. Spec. p.5 |
