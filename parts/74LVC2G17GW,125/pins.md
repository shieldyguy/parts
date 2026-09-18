# 74LVC2G17GW,125 — Nexperia dual non-inverting Schmitt buffer, 5 V tolerant inputs, IOFF, TSSOP6 (SOT363-2)

- datasheet: datasheet.pdf — Nexperia 74LVC2G17 product data sheet, Rev. 12, 21 August 2023
  (fetched from assets.nexperia.com; the LCSC link for C80500 returned an HTML page)
- package: SOT363-2 (TSSOP6, JEDEC SC-88), 0.65 mm pitch. Pin numbers from §7.1 Fig. "GW package"
  and Table 3 p.3: 1 1A, 2 GND, 3 2A, 4 2Y, 5 VCC, 6 1Y. The GV (SOT457) and XSON6 packages share
  the numbering; the filed symbol (LCSC C80500) numbers the same.
- supply pin: 5 (VCC)
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Sources: "T5 p.4" = Table 5 Limiting values; "T6 p.4" = Table 6 Recommended operating conditions;
"T7 p.5" = Table 7 Static characteristics (-40 to +85 C; the -40 to +125 C rows are p.6);
"T8 p.6" = Table 8 Dynamic characteristics; "T11 p.8" = Table 11 Transfer characteristics;
"§2 p.1" = Features and benefits.

The inputs have no clamp to VCC: VI is -0.5 to +6.5 V abs max and 0 to 5.5 V operating whatever
VCC is, VCC = 0 included (T5, T6 p.4). With VCC = 0 an input or output at 5.5 V draws IOFF, ±2 uA
max (T7 p.5): the part cannot be back-powered through a pin. With VCC present an output is -0.5 to
VCC+0.5 V, but T5 note 1 lets that be exceeded while IO stays within ±50 mA, so a 5 V source through
a series resistor onto a high output is a current question (the PMOS carries it into VCC), not a
voltage one. Latch-up exceeds 250 mA (§2 p.1).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 5 | VCC | power_in | in | 1.65 to 5.5 V operating; -0.5 to 6.5 V abs max | ICC 4 uA max at 5.5 V, inputs at a rail; ΔICC up to 500 uA per input held at VCC-0.6 V. 100 mA max into VCC | T5 p.4; T6 p.4; T7 p.5 |
| 2 | GND | ground | - | 0 V reference | 100 mA max out | T5 p.4 |
| 1,3 | 1A, 2A | logic_in | in | 0 to 5.5 V operating; -0.5 to 6.5 V abs max, at any VCC including 0 | Schmitt. At VCC 3.0 V: VT+ 1.30-2.20 V, VT- 0.60-1.50 V, hysteresis 0.40-1.20 V (-40 to +85 C); VT+ to 2.40 V at +125 C. II ±1 uA; IOFF ±2 uA at VCC = 0; CI 3.5 pF typ. IIK -50 mA below 0 V | T5 p.4; T6 p.4; T7 p.5; T11 p.8 |
| 6,4 | 1Y, 2Y | logic_out | out | 0 to VCC, push-pull; -0.5 to VCC+0.5 V abs max active, -0.5 to 6.5 V with VCC = 0 | VOL ≤ 0.55 V at 24 mA, VOH ≥ 2.3 V at -24 mA, VCC 3.0 V (85 C). IO ±50 mA abs max; the voltage limit may be exceeded while IO holds (T5 note 1). IOK -50 mA below 0 V. tpd 1.0-5.7 ns at VCC 3.0-3.6 V into 50 pF | T5 p.4 + note 1; T7 p.5; T8 p.6 |

Total dissipation 250 mW at -40 to +125 C, derating 3.7 mW/K above 83 C in SOT363-2 (T5 note 2 p.4).
HBM class 2 (over 2000 V), CDM class C3 (over 1000 V) (§2 p.1).
