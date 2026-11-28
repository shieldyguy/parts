# 74LV4052PW,118 — Nexperia dual 4-channel analog multiplexer/demultiplexer, 1.0 to 6.0 V

- datasheet: datasheet.pdf — Nexperia 74LV4052 Rev. 7, 29 March 2024
- package: TSSOP16 (SOT403-1, PW). Pin table p.3 (Table 2) checked against part.json pin by pin: no disagreement.
- supply pin: 16 (VCC), 7 (VEE)
- extracted: 2026-11-26

Drafted by Claude from the datasheet, 2026-11-26; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,5,2,4 | 2Y0,2Y1,2Y2,2Y3 | passive | io | VEE to VCC; switch current ±25 mA abs max; clamp current ±20 mA abs max beyond -0.5 V or VCC+0.5 V | switch 2 channels (pin 1 = 2Y0, 5 = 2Y1, 2 = 2Y2, 4 = 2Y3). RON(peak) at VCC 3.0 to 3.6 V, 1 mA: 80 Ω typ, 180 Ω max to 85 °C, 210 Ω max to 125 °C; RON(rail) 60 Ω typ, 130/150 Ω max; mismatch between channels 4 Ω typ. Leakage off and on 1.0 µA max at VCC 3.6 V, no typical given. With current into nYn the drop across the switch must stay under 0.4 V or VCC current flows out of nZ (Table 4 note 1). Capacitance 5 pF typ | Table 2 p.3; Table 4 p.4; Table 6 p.5-6; Table 7 p.6-7 |
| 3 | 2Z | passive | io | VEE to VCC; ±25 mA abs max | switch 2 common; 12 pF typ | Table 2 p.3; Table 4 p.4; Table 6 p.6 |
| 6 | E# | logic_in | in | 0 to VCC recommended; clamp current ±20 mA abs max | enable, active low: HIGH turns every switch off. VIH 2.0 V min, VIL 0.8 V max at VCC 2.7 to 3.6 V; leakage 1.0 µA max at 3.6 V; an input at VCC-0.6 V adds up to 500 µA of supply current | Table 2 p.3; Table 3 p.4; Table 5 p.4; Table 6 p.5 |
| 7 | VEE | power_in | in | at or below GND, inside the operating area of Fig. 5 | negative supply for the switches; tie to GND for single-supply use | Table 2 p.3; Fig. 5 p.5 |
| 8 | GND | ground | - | 0 V (reference) | logic ground; every table's voltages are referenced to it | Table 2 p.3; Table 6 p.5 |
| 9,10 | S1,S0 | logic_in | in | as pin 6 | channel select, shared by both switches (pin 9 = S1, 10 = S0): LL = nY0, LH = nY1 (S1 low, S0 high), HL = nY2, HH = nY3; thresholds as pin 6 | Table 2 p.3; Table 3 p.4; Table 6 p.5 |
| 11,12,14,15 | 1Y3,1Y0,1Y1,1Y2 | passive | io | as pin 1 | switch 1 channels (pin 12 = 1Y0, 14 = 1Y1, 15 = 1Y2, 11 = 1Y3) | Table 2 p.3; Table 4 p.4; Table 7 p.6-7 |
| 13 | 1Z | passive | io | as pin 3 | switch 1 common | Table 2 p.3 |
| 16 | VCC | power_in | in | -0.5 to +7.0 V abs max; 1.0 to 6.0 V recommended, 3.3 V typical | static characteristics guaranteed from 1.2 V; supply current 20 µA max to 85 °C, 40 µA max to 125 °C at VCC 3.6 V; total dissipation 500 mW, derating 8.5 mW/K above 91 °C in this package | Table 4 p.4; Table 5 p.4; Table 6 p.5 |
