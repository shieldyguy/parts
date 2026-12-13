# TPS2121RUXR — TI two-input power mux with reverse blocking, 2.8 to 22 V, 4.5 A, VQFN-HR-12

- datasheet: datasheet.pdf — TI TPS2120, TPS2121, SLVSEA3D, August 2018, revised September 2019
- package: VQFN-HR-12 (RUX), 2 x 2.5 mm
- supply pin: IN1, IN2 (the device runs from its inputs)
- extracted: 2026-12-08

Drafted by Claude from the datasheet, 2026-12-08. Pages are the sheet's printed page numbers. IN1, IN2 and OUT stand 24 V absolute; the control pins stand 6 V absolute, so a control pin tied to an input needs a divider. With PR1 and CP2 both below VREF (tied to GND) the higher input powers OUT; with both inputs invalid OUT is Hi-Z. On-resistance at VIN >= 5 V: 56 typ, 70 max at 25 C; 85 max to 85 C; 90 max to 105 C; 100 mohm max to 125 C. Leakage between an input and OUT with a voltage across them: +/-200 uA max at 25 C, +/-500 uA max over temperature. Quiescent 300 typ, 400 uA max from the input powering OUT; standby 15 typ, 25 uA max on the other. Undervoltage lockout 2.65 V typ rising, 2.55 V typ falling. Reverse current blocking is always on: trips at 0.2 to 2 A reverse (1 A typ) within 10 us typ and releases when OUT is within 25 mV typ of the input. Current limit set by RILM, 18 to 100 kohm: 44.2 kohm gives 2.5 A typ (2 to 3 A), 80 kohm 1.5 A typ (1 to 2 A); ILM below 1 kohm gives 2.5 A typ (1.5 to 3.5 A). The absolute-maximum table names PRI and SEL at 6 V; CP2, the TPS2121's pin in SEL's place, is taken as the same.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT | power | out | 0 to 22 V; 24 V abs max | power output, with pin 8 | Pin Functions p.4; 7.1 p.6; 7.3 p.6 |
| 2 | IN2 | power | in | 2.8 to 22 V; 24 V abs max | power input 2; 4.5 A continuous | Pin Functions p.4; 7.1 p.6; 7.3 p.6 |
| 3 | CP2 | analog | in | 0 to 5.5 V; 6 V abs max (as PRI) | compared with PR1 to set the switchover voltage; above VREF 1.06 V typ selects fast switchover; GND if not used | Pin Functions p.5; 7.5 p.8 |
| 4 | OV2 | analog | in | 0 to 5.5 V; 6 V abs max | IN2 overvoltage supervisor, active low enable; threshold VREF 1.06 V typ rising; GND if not used | Pin Functions p.5; 7.1 p.6; 7.5 p.8 |
| 5 | OV1 | analog | in | 0 to 5.5 V; 6 V abs max | IN1 overvoltage supervisor, active low enable; threshold VREF 1.06 V typ rising; GND if not used | Pin Functions p.4; 7.1 p.6; 7.5 p.8 |
| 6 | PR1 | analog | in | 0 to 5.5 V; 6 V abs max | priority enable; above VREF 1.06 V typ IN1 has priority; GND if not used | Pin Functions p.4; 7.1 p.6; 7.5 p.8 |
| 7 | IN1 | power | in | 2.8 to 22 V; 24 V abs max | power input 1; 4.5 A continuous | Pin Functions p.4; 7.1 p.6; 7.3 p.6 |
| 8 | OUT | power | out | 0 to 22 V; 24 V abs max | power output, with pin 1 | Pin Functions p.4; 7.1 p.6; 7.3 p.6 |
| 9 | ST | open-drain | out | 0 to 5.5 V; 6 V abs max | status: high when OUT is Hi-Z or on IN1, low on IN2; pull-up 6 to 20 kohm; GND if not used | Pin Functions p.4; 7.1 p.6; 7.3 p.6 |
| 10 | ILM | analog | out | - | current limit resistor to GND, 18 to 100 kohm | Pin Functions p.4; 7.3 p.6; 7.5 p.7 |
| 11 | SS | analog | out | 4 V max on the pin | capacitor to GND sets the input settling delay and the output soft start | Pin Functions p.4; 7.3 p.6 |
| 12 | GND | ground | - | 0 V | device ground | Pin Functions p.4 |
