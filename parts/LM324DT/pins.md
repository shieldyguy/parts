# LM324DT — ST quad low-power op amp, SO-14

- datasheet: datasheet.pdf — ST DS0985, Rev 8, September 2019 (LM124/LM224x/LM324x)
- package: SOIC-14 (SO14, D suffix)
- supply pin: 4 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Datasheet names the supplies VCC+ and VCC-; the filed symbol names them VCC (pin 4) and GND (pin 11), same pins. LM324DT is the plain LM324 (not A/W), so the LM324 rows apply.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,7,8,14 | OUT | analog_out | out | 0.02 to VCC-1.5 V | VOH 3.5 V min at VCC 5 V RL 2 kΩ (25 °C, 3 V over temp); 26 V min at VCC 30 V RL 2 kΩ, 27 V at 10 kΩ; VOL 20 mV max at RL 10 kΩ; source 20 mA min / 40 typ, sink 10 mA min; short to GND infinite, short to VCC hot above 15 V | §1 p.2 (Fig. 1); §2 p.4 (Table 1 note 2); §3 p.6-7 (Table 3) |
| 2,3,5,6,9,10,12,13 | IN | analog_in | in | -0.3 to 32 V | inverting 2,6,9,13; noninverting 3,5,10,12; abs max is absolute (LM324 row), either input can reach 32 V without damage regardless of VCC; Vid 32 V; Iin 50 mA when driven negative; VICM 0 to VCC-1.5 V at 25 °C (VCC-2 over temp); Iib 20 nA typ / 100 nA max | §1 p.2; §2 p.4 (Table 1 notes 1, 3); §2 p.5 (Table 2); §3 p.6-7 note 3 |
| 4 | VCC | power_in | in | 32 V abs max | VCC+; ±16 V dual; operating 3 to 30 V (±1.5 to ±15 V); ICC 0.7 mA typ / 1.2 mA max at 5 V, 3 mA max at 30 V (all amps) | §2 p.4 (Table 1); §2 p.5 (Table 2); §3 p.6 |
| 11 | GND | ground | - | 0 V | VCC- | §1 p.2 (Fig. 1) |
