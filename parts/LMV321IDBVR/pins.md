# LMV321IDBVR — TI single low-voltage rail-to-rail-output op amp, SOT-23-5

- datasheet: datasheet.pdf — TI SLOS263Y, Rev. Y, revised August 2023 (LMV358/LMV321/LMV324/LMV324S)
- package: SOT-23-5 (DBV)
- supply pin: 5 (V+)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Datasheet names the supply VCC+; the filed symbol names it V+ (same pin).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | + | analog_in | in | -0.2 to 5.7 V | 1IN+, noninverting; abs max is absolute vs GND, not rail-relative; differential VID ±5.5 V abs max; VICR 0 to 4 V min (typ -0.2 to 4.2 V) at VCC 5 V; IIB 15 nA typ / 250 nA max | §5 p.3 (Table 5-2); §6.1 p.5; §6.8 p.7 |
| 2 | GND | ground | - | 0 V | negative supply / reference for all abs-max voltages | §5 p.3 (Table 5-2); §6.1 p.5 note 2 |
| 3 | - | analog_in | in | -0.2 to 5.7 V | 1IN-, inverting; same ratings as pin 1 | §5 p.3 (Table 5-2); §6.1 p.5 |
| 4 | OUT | analog_out | out | 0.18 to V+-0.1 V | worst case at 25 °C, VCC 5 V, RL 10 kΩ to 2.5 V (typ 65 mV to VCC-10 mV); RL 2 kΩ: 0.3 V to VCC-0.3 V; IOS 40 mA typ (5 mA min source, 10 mA min sink); short to GND unlimited, short to VCC destructive | §5 p.3; §6.1 p.5 note 4; §6.8 p.7 |
| 5 | V+ | power_in | in | 5.5 V abs max | VCC+; recommended 2.7 to 5.5 V; ICC 130 µA typ / 250 µA max at 5 V | §6.1 p.5; §6.3 p.5; §6.8 p.7 |
