# AP63205WU-7 — 3.8V–32V input, 2A synchronous buck converter, fixed 5.0V output

- datasheet: datasheet.pdf — Diodes Incorporated DS41326 Rev. 3-2, November 2024. One family
  datasheet covers AP63200/AP63201/AP63203/AP63205; §Ordering Information p.16 lists
  AP63205WU-7 by orderable part number (TSOT26, PWM/PFM, 1100 kHz, 5 V), so nothing here is
  inferred from a sibling.
- package: TSOT-23-6 (the filed name; the datasheet calls this same 6-pin outline TSOT26), from
  the Pin Assignments diagram p.1 and §Ordering Information p.16.
  The filed part.json is TSOT-23-6_L2.9-W1.6-P0.95-LS2.8-BL. The two names are one body:
  §Package Outline Dimensions p.17 gives D 2.900 mm typ and E1 1.600 mm typ, matching the
  filed footprint's L2.9-W1.6 at 0.95 mm pitch. The sibling AP63203WU-7 is filed under the
  other spelling, TSOT-26_L2.9-W1.6-P0.95-LS2.8-BL, for the identical part body.
- supply pin: 3 (VIN)
- extracted: 2026-09-15

**Which pins the AP63205 has.** All four family variants share one 6-pin TSOT26 pinout — FB, EN,
VIN, GND, SW, BST (Pin Assignments p.1). The AP63205 gains no pin and loses none. What differs
is what FB does: §9 Setting the Output Voltage p.12 says AP63203 and AP63205 are fixed at 3.3 V
and 5 V, while AP63200/AP63201 are adjustable from 0.8 V through an external divider. The
Pin Descriptions table p.2 is written for the adjustable parts — its FB line, "Connect this pin
to the resistive divider of the output", does not describe the AP63205. Figure 21 p.9, the
typical application circuit for AP63203/AP63205, ties FB straight to the output rail with no
divider and no feedforward cap, and §Electrical Characteristics p.5 specifies VFB for the
AP63205 as 4.95–5.00–5.05 V, i.e. the full output voltage at the pin rather than an 0.8 V
reference. **There is no VOUT pin.** The 5 V rail is taken from the inductor, and FB is how the
part senses it — a missing feedback divider on this part is correct, not an omission.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | FB | analog_in | in | Regulates to 5.00 V (4.95 to 5.05 V); abs max -0.3 to +6.0 V | Output sense for the fixed 5 V variant; wire directly to the 5 V rail, no divider. Limit specified in continuous conduction mode (symbol VFB). Abs max sits only 1.0 V above the regulated rail — nothing else may drive this pin | §Electrical Characteristics p.5 (VFB, AP63205 row); §Absolute Maximum Ratings p.4 (VFB); Fig. 21 p.9; §9 Setting the Output Voltage p.12 |
| 2 | EN | logic_in | in | Abs max -0.3 to +35.0 V; logic high ≥1.23 V, logic low ≤1.05 V, 1.18 V typ threshold | High-voltage input (symbols VEN, VEN_H, VEN_L). §3 Enable p.11 states the pin may be tied directly to VIN for automatic start, so EN at the 12 V rail is within spec. Internal 20 kΩ plus a 1.5 µA pull-up means open = enabled; a 4 µA hysteresis source programs VIN UVLO through an external divider. Input current 5.5 µA typ at 1.5 V | §Absolute Maximum Ratings p.4 (VEN); §Electrical Characteristics p.5; §Pin Descriptions p.2; §3 Enable p.10–11 |
| 3 | VIN | power_in | in | Abs max -0.3 to +35.0 V continuous, -0.3 to +40.0 V for 400 ms; recommended operating 3.8 to 32 V | Board's 12 V rail sits inside both. Internal VIN undervoltage lockout rises 3.30–3.50–3.70 V with 440 mV hysteresis; the part disables below 3.1 V. Bypass to GND with 10 µF | §Absolute Maximum Ratings p.4 (VIN); §Recommended Operating Conditions p.4; §Electrical Characteristics p.5 (UVLO); §4 Undervoltage Lockout p.11; Table 3 p.13 |
| 4 | GND | ground | - | 0 V | Power ground | §Pin Descriptions p.2 |
| 5 | SW | power_out | out | Abs max -1.0 V to VIN+0.3 V | Switching node; swings between GND and VIN every cycle at 1100 kHz on this variant, ±6% spread spectrum. Output LC hangs here — 4.7 µH for the 5 V part. The bootstrap cap returns to this node (symbol VSW) | §Absolute Maximum Ratings p.4 (VSW); §Pin Descriptions p.2; §Electrical Characteristics p.5 (fSW, AP63205 row); Table 3 p.13 |
| 6 | BST | power_in | in | Abs max VSW-0.3 V to VSW+6.0 V | High-side gate drive supply, referenced to the SW pin, not to ground. 100 nF from SW to BST is required. A refresh circuit turns the low-side switch on for 220 ns whenever this cap falls below 2.3 V, restoring it above 2.85 V | §Absolute Maximum Ratings p.4 (VBST); §Pin Descriptions p.2; §13 Bootstrap Capacitor p.14 |

Two thermal numbers contradict themselves inside this revision, noted here so neither gets
quoted as settled: §Absolute Maximum Ratings p.4 gives TJ +160 °C while §8 Power Derating
Characteristics p.12 calls +125 °C the absolute maximum junction temperature; §Electrical
Characteristics p.5 gives thermal shutdown +160 °C typ while §7 Thermal Shutdown p.11 says
+150 °C with recovery at +130 °C. Design to the lower of each pair.
