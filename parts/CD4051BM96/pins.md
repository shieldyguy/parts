# CD4051BM96 — TI CMOS single 8-channel analog multiplexer/demultiplexer, SOIC-16

- datasheet: datasheet.pdf — TI SCHS047H, revised April 2015
- package: SOIC-16 (M, D)
- supply pin: 16 (VDD)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Three supplies: VDD (positive), VSS (logic ground, pin 8), VEE (analog negative, pin 7, at or below VSS). Analog signals run VEE to VDD; the select and inhibit logic swings VSS to VDD. VDD-VEE 20 V abs max, all voltages referenced to VSS. The symbol's pin names fold the channel labels oddly (pin 1 "CHANNELS 4", pin 2 "IN/OUT 6"); the pin numbers match the datasheet.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2,4,5,12,13,14,15 | CH4, CH6, CH7, CH5, CH3, CH0, CH1, CH2 | passive | io | (VEE) to (VDD) | channel in/out (CH 0 on 13, 1 on 14, 2 on 15, 3 on 12, 4 on 1, 5 on 5, 6 on 2, 7 on 4); bidirectional analog switch; rON 470 typ / 1050 Ohm max at VDD 5 V, 180 / 400 Ohm at VDD 10 V; DC input current 10 mA abs max | Pin Functions p.3; §6.1 p.5; §6.5 p.6 |
| 3 | COM OUT/IN | passive | io | (VEE) to (VDD) | common out/in; same switch as the selected channel; 10 mA abs max | Pin Functions p.3; §6.1 p.5 |
| 6 | INH | logic_in | in | -0.5 to VDD+0.5 | inhibit, high disables all channels; referenced to VSS; VIL 1.5 V max, VIH 3.5 V min at VDD 5 V; input current 10 mA abs max | Pin Functions p.3; §6.1 p.5; §6.5 p.8 |
| 7 | VEE | power_in | in | (VDD-20) to 0 V | negative analog supply; tie to VSS for single-supply use; VDD-VEE 20 V abs max | Pin Functions p.3; §6.1 p.5 |
| 8 | VSS | ground | - | 0 V | logic ground, the reference for all ratings | Pin Functions p.3; §6.1 p.5 |
| 9,10,11 | C, B, A | logic_in | in | -0.5 to VDD+0.5 | channel select (A LSB); referenced to VSS; VIL 1.5 V max, VIH 3.5 V min at VDD 5 V | Pin Functions p.3; §6.1 p.5; §6.5 p.8 |
| 16 | VDD | power_in | in | 20 V abs max; 3 to 20 V operating | positive supply; 20 V is VDD-VEE; IDD 5 uA max at 5 V, 25 C | Pin Functions p.3; §6.1 p.5; Features p.1; §6.5 p.6 |
