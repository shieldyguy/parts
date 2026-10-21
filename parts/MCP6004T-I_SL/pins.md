# MCP6004T-I/SL — Microchip quad 1 MHz RRIO op amp

- datasheet: datasheet.pdf — Microchip DS20001733L, Rev L (2020); ww1.microchip.com/downloads/en/DeviceDoc/MCP6001-1R-1U-2-4-1-MHz-Low-Power-Op-Amp-DS20001733L.pdf
- package: SOIC-14 (SL) — same pinout as PDIP-14 and TSSOP-14 (Package Types, p.1)
- supply pin: 4 (VDD)
- extracted: 2026-10-21

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VOUTA | analog_out | out | VSS+25 mV to VDD-25 mV at VDD 5.5 V, RL 10k to VDD/2, 0.5 V overdrive; ±30 mA abs max; short-circuit ±6 mA typ at 1.8 V, ±23 mA typ at 5.5 V, continuous | rail-to-rail output; 45° phase margin typ driving 500 pF | §1.0 Abs Max p.3; DC Specs p.3; Description p.1 |
| 2 | VINA- | analog_in | in | VSS-1.0 V to VDD+1.0 V abs max; ±2 mA abs max; differential up to VDD-VSS | rail-to-rail input, VCMR VSS-0.3 to VDD+0.3 V; IB ±1 pA typ; VOS ±4.5 mV max at 25 °C | §1.0 Abs Max p.3; DC Specs p.3 |
| 3 | VINA+ | analog_in | in | as pin 2 | as pin 2 | §1.0 Abs Max p.3; DC Specs p.3 |
| 4 | VDD | power_in | in | VDD-VSS 7.0 V abs max; 1.8 to 6.0 V operating; ±30 mA abs max | IQ 100 µA typ, 170 µA max per amplifier; GBWP 1 MHz, SR 0.6 V/µs | §1.0 Abs Max p.3; DC Specs p.3; AC Specs p.4 |
| 5 | VINB+ | analog_in | in | as pin 2 | as pin 2 | §1.0 Abs Max p.3; DC Specs p.3 |
| 6 | VINB- | analog_in | in | as pin 2 | as pin 2 | §1.0 Abs Max p.3; DC Specs p.3 |
| 7 | VOUTB | analog_out | out | as pin 1 | as pin 1 | §1.0 Abs Max p.3; DC Specs p.3 |
| 8 | VOUTC | analog_out | out | as pin 1 | as pin 1 | §1.0 Abs Max p.3; DC Specs p.3 |
| 9 | VINC- | analog_in | in | as pin 2 | as pin 2 | §1.0 Abs Max p.3; DC Specs p.3 |
| 10 | VINC+ | analog_in | in | as pin 2 | as pin 2 | §1.0 Abs Max p.3; DC Specs p.3 |
| 11 | VSS | power_in | in | VDD-VSS 7.0 V abs max; ±30 mA abs max | ground in single-supply use | §1.0 Abs Max p.3 |
| 12 | VIND+ | analog_in | in | as pin 2 | as pin 2 | §1.0 Abs Max p.3; DC Specs p.3 |
| 13 | VIND- | analog_in | in | as pin 2 | as pin 2 | §1.0 Abs Max p.3; DC Specs p.3 |
| 14 | VOUTD | analog_out | out | as pin 1 | as pin 1 | §1.0 Abs Max p.3; DC Specs p.3 |
