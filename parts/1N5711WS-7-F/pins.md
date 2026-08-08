# 1N5711WS-7-F — 70 V surface-mount small-signal Schottky barrier diode (SOD-323)

- datasheet: datasheet.pdf — Diodes Inc. DS31033 Rev. 14-2, revised July 2022
- package: SOD-323, 2-pin
- extracted: 2026-08-04

Pinout note: this datasheet does not print a numbered device schematic (only
a "Top View" outline with the cathode identified by the band, p.1). No
netlist pin/number cross-reference is given here either. The rows below
follow the standard 2-terminal diode convention (cathode = pin 1, banded
end) used industry-wide and by this same manufacturer's numbered SOD
datasheets (e.g. their SOD-123 parts) — **flagged as an inferred numbering,
not one printed on this specific datasheet.** Verify pin 1/2 against the
actual schematic symbol before trusting the polarity assignment below.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | Cathode | passive | - | VRRM = VRWM = VR = 70 V abs max; V(BR)R = 70 V min @ IR = 10 µA | banded end, p.1 Top View; pin number inferred, not printed | p.1 Top View (band); §Maximum Ratings / §Electrical Characteristics p.2 |
| 2 | Anode | passive | - | VF = 0.41 V typ / -- max @ IF = 1.0 mA (1.00 V max @ IF = 15 mA, the rated IFM) | pin number inferred, not printed | §Electrical Characteristics p.2 |
