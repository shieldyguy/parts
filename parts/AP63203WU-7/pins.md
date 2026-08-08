# AP63203WU-7 — 3.8V–32V input, 2A synchronous buck converter, fixed 3.3V output

- datasheet: datasheet.pdf — Diodes Incorporated DS41326 Rev. 3-2, revised November 2024
- package: TSOT26 (6-pin), confirmed from datasheet Pin Assignments diagram — the AP63200/AP63201/AP63203/AP63205
  family ships in one package, TSOT26, regardless of the "-7" tape/reel suffix
- supply pin: 3 (VIN)
- extracted: 2026-08-04

Output voltage: **fixed**, not adjustable. AP63203 is the fixed-3.3V variant of this family (AP63205 is fixed
5.0V; only AP63200/AP63201 are externally adjustable via an FB resistor divider). The typical application
circuit for AP63203/AP63205 (Figure 21, p.9) ties FB directly to VOUT with no external divider — confirming
the board's missing feedback divider is expected, not an omission. VFB regulation is specified 3.27–3.33V
(CCM) at the FB pin, matching the fixed 3.3V output.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | FB | analog_in | in | Regulates to 0.8V internal ref (792–808 mV typ window); abs max -0.3V to +6.0V | Tied directly to VOUT for fixed 3.3V output, no divider needed | §Pin Descriptions p.2; §Absolute Maximum Ratings p.4; Fig. 21 p.9 |
| 2 | EN | logic_in | in | Abs max -0.3V to +35.0V; VIH ≥1.23V, VIL ≤1.05V (1.18V typ rising threshold) | Digital enable; may be tied directly to VIN for auto-start | §Pin Descriptions p.2; §Absolute Maximum Ratings p.4; §Electrical Characteristics p.5 |
| 3 | VIN | power_in | in | Abs max -0.3V to +35.0V DC (-0.3 to +40.0V for ≤400ms transient); recommended operating range 3.8V–32V | Board feeds 12V — well within both abs max and recommended range | §Absolute Maximum Ratings p.4; §Recommended Operating Conditions p.4 |
| 4 | GND | ground | - | 0V | Power ground | §Pin Descriptions p.2 |
| 5 | SW | power_out | out | Swings -1.0V to VIN+0.3V (abs max); switches between GND and VIN each cycle | Switching node; LC filter (L then output cap) connects here | §Pin Descriptions p.2; §Absolute Maximum Ratings p.4 |
| 6 | BST | power_in | in | Abs max VSW-0.3V to VSW+6.0V | High-side gate-drive boost supply; 100nF cap from SW to BST required | §Pin Descriptions p.2; §Absolute Maximum Ratings p.4 |
