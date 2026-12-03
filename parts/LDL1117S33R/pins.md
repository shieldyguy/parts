# LDL1117S33R — ST 1.2 A low-dropout regulator, fixed 3.3 V, 2.6-18 V in, SOT-223

- datasheet: datasheet.pdf — ST LDL1117, DocID030319 Rev 3, July 2017
- package: SOT-223; the tab (filed pin 4) is VOUT
- supply pin: 3 (VIN)
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against pp.6, 8, 9 and 10.

Sources: "p.6" = Table 1 Pin description; "p.8" = Table 2 Absolute maximum ratings, Table 3
Thermal data; "p.9" = Table 4 Electrical characteristics (TJ 25 C, CIN 1 uF, COUT 4.7 uF);
"p.10" = 6.1 protections, 6.2 capacitor selection.

No enable pin. Dropout 350 mV typ, 600 mV max at 1.2 A over temperature, so 3.3 V out needs
3.9 V in at full load; at 5 V in it carries 1.7 V x the load (0.85 W at 0.5 A; RthJA 120 C/W on
the reference board, 15 C/W to the case). Capacitors: at least 1 uF X5R/X7R at VIN, and
4.7 uF ceramic at VOUT for stability (p.10); the library holds 1 uF and 4.7 uF at 50 V.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | GND | ground | - | 0 V | | p.6 |
| 2 | VOUT | power_out | out | -0.3 to VIN+0.3 | 3.3 V, +-2% at 25 C, +-3% over -40 to 125 C; 1.2 A rated, current limit 1.5 A min (2 typ, with SOA foldback); 4.7 uF ceramic to GND | p.6; p.8; p.9; p.10 |
| 3 | VIN | power_in | in | -0.3 to 20 V abs max | operating 2.6 to 18 V; UVLO turn-on 2.3-2.4 V, 200 mV hysteresis; Iq 250 uA typ, 500 max; at least 1 uF to GND at the pin | p.6; p.8; p.9; p.10 |
| 4 | VOUT | power_out | out | -0.3 to VIN+0.3 | the tab, tied to VOUT; the heat path | p.6; p.8 |
