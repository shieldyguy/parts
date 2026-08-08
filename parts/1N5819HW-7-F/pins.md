# 1N5819HW-7-F — 1.0 A surface-mount Schottky barrier rectifier (SOD-123)

- datasheet: datasheet.pdf — Diodes Inc. DS30217 Rev. 22-2, revised April 2026
- package: SOD-123, 2-pin
- extracted: 2026-08-04

Pinout is explicit in the datasheet's own Device Schematic (p.1): "1 O—
CATHODE ▷|— ANODE —O 2", also matching the Marking Information diagram
(pin 1 on the left, pin 2 on the right of the SL/YM marking).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | Cathode | passive | - | VRRM = 40 V abs max (VR(BR) = 40 V min @ IR = 1.0 mA) | | p.1 Device Schematic & Product Summary; §Maximum Ratings / §Electrical Characteristics p.2 |
| 2 | Anode | passive | - | VF = 0.450 V max @ IF = 1.0 A (0.320 V max @ 0.1 A, 0.750 V max @ 3.0 A) | IO(AV) = 1.0 A rated, IFSM = 25 A (8.3 ms surge) | p.1 Device Schematic; §Electrical Characteristics / §Maximum Ratings p.2 |
