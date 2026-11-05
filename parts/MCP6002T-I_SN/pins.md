# MCP6002T-I/SN — Microchip dual 1 MHz low-power rail-to-rail op amp, SOIC-8

- datasheet: datasheet.pdf — Microchip DS20001733L, Revision L, March 2020 (MCP6001/1R/1U/2/4)
- package: SOIC-8 (SN, 150 mil)
- supply pin: 8 (VDD)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Symbol names pin 4 -VSS; datasheet VSS (same pin).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUTA | analog_out | out | VSS+0.025 to VDD-0.025 V | rail-to-rail; worst case at VDD 5.5 V with 0.5 V overdrive, RL 10 kΩ to VDD/2; ISC ±23 mA typ at 5.5 V, continuous; output/supply pin current ±30 mA abs max; output pin abs max VSS-0.3 to VDD+0.3 V | §1.0 p.3 (Abs. Max., DC Elec. Spec.); Table 3-1 p.11 |
| 2 | -INA | analog_in | in | VSS-1.0 to VDD+1.0 | inverting A; input current ±2 mA abs max; difference input up to VDD-VSS; VCMR VSS-0.3 to VDD+0.3 V; IB ±1 pA typ | §1.0 p.3; §4.1.2; Table 3-1 p.11 |
| 3 | +INA | analog_in | in | VSS-1.0 to VDD+1.0 | noninverting A; same as pin 2 | §1.0 p.3; Table 3-1 p.11 |
| 4 | -VSS | ground | - | 0 V | VSS, negative supply (ground in single-supply use) | Table 3-1 p.11; §3.3 p.11 |
| 5 | +INB | analog_in | in | VSS-1.0 to VDD+1.0 | noninverting B; same as pin 2 | §1.0 p.3; Table 3-1 p.11 |
| 6 | -INB | analog_in | in | VSS-1.0 to VDD+1.0 | inverting B; same as pin 2 | §1.0 p.3; Table 3-1 p.11 |
| 7 | OUTB | analog_out | out | VSS+0.025 to VDD-0.025 V | channel B; same as pin 1 | §1.0 p.3; Table 3-1 p.11 |
| 8 | VDD | power_in | in | VDD-VSS 7.0 V abs max | operates 1.8 to 6.0 V; IQ 100 µA typ / 170 max per amplifier at 5.5 V | §1.0 p.3; Table 3-1 p.11 |
