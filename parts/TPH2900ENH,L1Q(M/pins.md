# TPH2900ENH,L1Q(M — Toshiba 200 V N-channel MOSFET, 24 mOhm, SOP Advance

- datasheet: datasheet.pdf — Toshiba TPH2900ENH, Rev.4.0, 2019-10-18 (LCSC copy)
- package: SOP Advance (5 x 6 mm), 8 leads plus drain tab
- supply pin: none
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

The datasheet numbers the leads 1-3 source, 4 gate, 5-8 drain (p.1). The filed symbol has one
drain pin, 5, and the filed footprint's pad 5 is the whole drain: leads 5-8 and the tab.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 4 | G | analog_in | in | ±20 V abs max | Vth 2.0-4.0 V at VDS 10 V, ID 1 mA; IGSS ±0.1 uA at ±20 V; Ciss 1700/2200 pF, Qg 22 nC, Qgs1 9.0 nC, Qgd 4.4 nC; rg 4.0/6.0 Ohm | 4 p.2; 6.1-6.3 p.3 |
| 1,2,3 | S | passive | - | - | source; body diode VDSF -1.2 V max at 33 A; IDRP 102 A pulsed | 6.4 p.3 |
| 5 | D | passive | - | 200 V abs max drain to source | ID 33 A continuous (Tc 25 C), 102 A for 1 ms; RDS(ON) 24/29 mOhm at VGS 10 V, 16.5 A; IDSS 10 uA at 200 V; V(BR)DSS 200 V min at 10 mA; EAS 176 mJ single pulse, IAR 33 A; PD 78 W (Tc 25 C), 2.8 W on board (a); Rth(ch-c) 1.60 C/W, Rth(ch-a) 44.6 C/W on board (a) | 4 p.2; 5 p.2; 6.1 p.3 |

Channel -55 to 150 C (4 p.2).
