# 74LVC1G125GV-TP — single bus buffer, 3-state, SOT-23-5

- datasheet: datasheet-nexperia.pdf — Nexperia 74LVC1G125, Rev. 17.1, 3 September 2024.
  The filed part is TECH PUBLIC's second source of the same function and pinout
  (JLC lists 1.65 to 5.5 V, 24 mA, SOT-23-5); TECH PUBLIC's own sheet was not
  fetched, so every number below is Nexperia's and the clone is assumed to match.
- package: SOT-23-5 (Nexperia's GV, SC-74A), pinout confirmed against part.json:
  1 G#, 2 INA, 3 GND, 4 OUTY, 5 VCC
- supply pin: 5 (VCC)
- extracted: 2026-09-14

Drafted by Claude from the datasheet, 2026-09-14; Chris to ratify.

Pin numbering agrees between part.json and the datasheet's GV package (Table 3,
p.4): 1 OE, 2 A, 3 GND, 4 Y, 5 VCC. part.json names OE "G#" and A/Y "INA"/"OUTY".

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | G# (OE) | logic_in | in | 0 to 5.5 V operating; -0.5 to 6.5 V abs max, regardless of VCC | Active low: L passes A to Y, H puts Y in high-Z. Schmitt input. VIH 2.0 V min and VIL 0.8 V max at VCC 2.7 to 3.6 V. Input leakage ±1 µA max. Tolerant of 5 V while running from 3.3 V. | Table 5 p.4; Table 6 p.5; Table 7 p.5 |
| 2 | INA (A) | logic_in | in | 0 to 5.5 V operating; -0.5 to 6.5 V abs max | Same thresholds and tolerance as pin 1. Input transition rate 10 ns/V max at VCC 2.7 to 5.5 V. | Table 5 p.4; Table 6 p.5; Table 7 p.5 |
| 3 | GND | ground | - | 0 V | Ground current -100 mA abs max. | Table 5 p.4 |
| 4 | OUTY (Y) | logic_out | out | 0 to VCC, push-pull, or high-Z with OE high | ±24 mA rated at VCC 3.0 V: VOH 2.3 V min at -24 mA, VOL 0.55 V max at 24 mA (-40 to +85 °C). Output current ±50 mA abs max; output clamp ±50 mA abs max for VO above VCC or below 0 V. tpd 2.1 ns typ, 4.5 ns max at VCC 3.0 to 3.6 V. Off-state leakage ±2 µA. IOFF: with VCC at 0 V the output blocks backflow up to 5.5 V. | Table 5 p.4; Table 7 p.5; Table 8 p.7 |
| 5 | VCC | power_in | in | 1.65 to 5.5 V operating; -0.5 to 6.5 V abs max | Supply current 4 µA max static; 500 µA max extra per input held at VCC - 0.6 V. Total dissipation 250 mW, derating 3.8 mW/K above 85 °C for SOT753. | Table 5 p.4; Table 6 p.5; Table 7 p.6 |
