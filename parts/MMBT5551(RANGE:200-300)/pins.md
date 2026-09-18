# MMBT5551(RANGE:200-300) — CJ/JSCJ 160 V NPN transistor, SOT-23, hFE 200-300 bin

- datasheet: datasheet.pdf — Jiangsu Changjiang Electronics Technology (JSCJ) MMBT5551, dated C, Mar, 2013 (no revision letter printed)
- package: SOT-23 (3-pin). The datasheet's outline marks 1. BASE, 2. EMITTER, 3. COLLECTOR; part.json (LCSC C2145) gives 1 B, 2 E, 3 C. They agree.
- supply pin: none
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B | analog_in | in | 6 V abs max reverse emitter-base | VEBO 6 V; V(BR)EBO 6 V min at IE 10 uA; IEBO 50 nA max at VEB 4 V; VBE(sat) 1 V max at IC 10 mA, IB 1 mA | Maximum Ratings and Electrical Characteristics tables p.1 |
| 2 | E | passive | - | 160 V abs max emitter-to-collector; 6 V abs max reverse emitter-to-base | the return terminal | Maximum Ratings p.1 |
| 3 | C | passive | - | 160 V abs max; 600 mA | VCEO 160 V, VCBO 180 V; V(BR)CEO 160 V min at IC 1 mA; ICBO 50 nA max at VCB 120 V; hFE 80 min at VCE 5 V, IC 1 mA; 200-300 at IC 10 mA (the H rank this part number carries); 50 min at 50 mA; VCE(sat) 0.15 V max at 10 mA / 1 mA; PC 300 mW, RθJA 416 C/W; fT 100-300 MHz; Cob 6 pF | Maximum Ratings, Electrical Characteristics and hFE classification tables p.1 |

Junction 150 C max, storage -55 to 150 C (Maximum Ratings p.1).
