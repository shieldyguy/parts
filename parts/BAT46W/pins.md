# BAT46W — 100 V 150 mA small-signal Schottky, SOD-123

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) BAT46W, Rev 2.0 (LCSC copy)
- package: SOD-123, 2-terminal
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Pin 1 is the anode and pin 2 the cathode in the filed symbol (C7420332); the datasheet marks
only the cathode line on the body (p.1).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A | passive | - | 100 V abs max reverse across the part | the anode; IF(AV) 150 mA average, 750 mA surge; VF max 250 mV at 0.1 mA, 450 mV at 10 mA, 1000 mV at 250 mA; IFRM 350 mA; IFSM 750 mA for one 8.3 ms half sine | p.1 Maximum Ratings; p.2 Electrical Characteristics |
| 2 | K | passive | - | 100 V abs max reverse | VRRM 100 V, VRMS 70 V; IR max 0.3 uA at 1.5 V, 0.5 uA at 10 V, 1.0 uA at 50 V, 2.0 uA at 75 V; CT 20 pF at 0 V, 12 pF at 1 V | p.1 Maximum Ratings; p.2 Electrical Characteristics |

PD 500 mW, RθJ-A 200 C/W; junction 125 C max, storage -55 to +150 C (p.1).
