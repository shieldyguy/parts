# SN74LVC2G17DCKR — TI dual non-inverting Schmitt buffer, 5.5 V inputs, Ioff, SC70-6 (DCK)

- datasheet: datasheet.pdf — TI SN74LVC2G17, SCES381N, January 2002, revised January 2015
  (fetched from ti.com/lit/ds/symlink/sn74lvc2g17.pdf)
- package: SC70-6 (DCK), 0.65 mm pitch; the LCSC filing (C50714) uses the same EasyEDA footprint as
  Nexperia's 74LVC2G17GW. Pin numbers from §6 Pin Functions p.3: 1 1A, 2 GND, 3 2A, 4 2Y, 5 VCC, 6 1Y,
  the same as the Nexperia GW.
- supply pin: 5 (VCC)
- extracted: 2026-10-21

Drafted by Claude from the datasheet, 2026-10-21; Chris to ratify.

Sources: "7.1 p.4" = Absolute Maximum Ratings; "7.3 p.4" = Recommended Operating Conditions;
"7.5 p.5" = Electrical Characteristics; "7.6 p.6" = Switching Characteristics -40 to 85 C;
"§1 p.1" = Features.

The inputs have no clamp to VCC: VI is -0.5 to 6.5 V abs max and 0 to 5.5 V operating, with no
VCC term in either (7.1, 7.3 p.4); IIK -50 mA is the only input clamp, for VI < 0. With VCC = 0 an
input or output at 5.5 V draws Ioff, ±10 uA max (7.5 p.5), and §1 names Ioff for partial power-down
and back-drive protection: the part cannot be back-powered through a pin. An output in the high or
low state is -0.5 to VCC+0.5 V, which note 2 lets be exceeded while IO stays within ±50 mA.
Latch-up exceeds 100 mA per JESD 78 Class II (§1 p.1).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 5 | VCC | power_in | in | 1.65 to 5.5 V operating; -0.5 to 6.5 V abs max | ICC 10 uA max, inputs at a rail; ΔICC up to 500 uA per input held at VCC-0.6 V. ±100 mA max through VCC or GND | 7.1 p.4; 7.3 p.4; 7.5 p.5 |
| 2 | GND | ground | - | 0 V reference | ±100 mA max | 7.1 p.4 |
| 1,3 | 1A, 2A | logic_in | in | 0 to 5.5 V operating; -0.5 to 6.5 V abs max, at any VCC including 0 | Schmitt. At VCC 3.0 V: VT+ 1.3-2.0 V, VT- 0.8-1.3 V, hysteresis 0.4-1.1 V, the same -40 to +85 C and -40 to +125 C. II ±5 uA; Ioff ±10 uA at VCC = 0; Ci 4 pF typ at 3.3 V. IIK -50 mA below 0 V | 7.1 p.4; 7.3 p.4; 7.5 p.5 |
| 6,4 | 1Y, 2Y | logic_out | out | 0 to VCC, push-pull; -0.5 to VCC+0.5 V abs max active, -0.5 to 6.5 V powered off | VOL ≤ 0.55 V at 24 mA, VOH ≥ 2.3 V at -24 mA, VCC 3.0 V. IO ±50 mA abs max. IOK -50 mA below 0 V. tpd 2.2-5.4 ns at VCC 3.3 V ±0.3 V (5.9 ns to 125 C) | 7.1 p.4 + note 2; 7.5 p.5; 7.6, 7.7 p.6 |

RθJA 259 C/W in DCK (7.4 p.5). ESD HBM 2000 V, CDM 1000 V (7.2 p.4).
