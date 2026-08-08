# LM5106MMX/NOPB — 100 V half-bridge gate driver, programmable dead-time

- datasheet: datasheet.pdf — TI SNVS424D, revised December 2014
- package: VSSOP-10 (DGS)
- supply pin: 1 (VDD)
- extracted: 2026-08-04

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VDD | power_in | in | -0.3 to 18 V abs max | recommended operating 8-14 V; decouple to VSS close to IC | §6.1 p.4, §6.3 p.4 |
| 2 | HB | power_in | in | HB-HS: -0.3 to 18 V; HB-VSS: up to 118 V | floating bootstrap supply for high-side driver; bootstrap cap between HB and HS | §6.1 p.4 |
| 3 | HO | logic_out | out | HS to HB (nominal); abs max HS-0.3 to HB+0.3 | push-pull high-side gate drive, references the floating HS/HB rail, not VDD/VSS | §5 p.3, §6.1 p.4 |
| 4 | HS | passive | in | -1 to 100 V (rec. operating); abs max 100 V | high-side MOSFET source / switch-node return for HO and HB; clamped by external low-side FET body diode — footnote allows more negative transients down to VDD-15V | §6.1 p.4 (note 3), §6.3 p.4 |
| 6 | RDT | analog_out | out | -0.3 to 5 V abs max | resistor to VSS programs dead-time; VRDT nominal 3 V typ, IRDT current limit 0.75-2.25 mA (RDT=0V) | §6.1 p.4, §6.5 p.5 |
| 7 | EN | logic_in | in | -0.3 to VDD+0.3 | 100-500 kΩ internal pulldown (200 kΩ typ); LO and HO held low when EN is low | §5 p.3, §6.1 p.4, §6.5 p.5 |
| 8 | IN | logic_in | in | -0.3 to VDD+0.3 | 100-500 kΩ internal pulldown (200 kΩ typ); high-side FET on / low-side FET off when IN is high | §5 p.3, §6.1 p.4, §6.5 p.5 |
| 9 | VSS | ground | in | 0 V reference | all signals referenced to this ground | §5 p.3 |
| 10 | LO | logic_out | out | 0 to VDD | push-pull, 1.8 A peak sink / 1.2 A peak source | §5 p.3, §6.1 p.4, §6.5 p.5 |
| 5 | NC | nc | - | not connected | package pin, no netlist connection | §5 p.3 |
