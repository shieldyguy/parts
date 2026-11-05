# SN65HVD230DR — TI 3.3 V CAN transceiver with standby mode, SOIC-8

- datasheet: datasheet.pdf — TI SLOS346K, revised February 2011
- package: SOIC-8 (D)
- supply pin: 3 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. VCC 3 to 3.6 V operating; D and R are 5 V-tolerant only to VCC+0.5, not to 5 V.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | D | logic_in | in | -0.5 to VCC+0.5 | driver input, low = dominant; VIH 2 V min, VIL 0.8 V max; IIL -30 uA (internal pull-up) | Terminal Functions p.4; Abs. Max. p.6; Rec. Op. Cond. p.6; Driver Electrical Characteristics p.7 |
| 2 | GND | ground | - | 0 V | ground | Terminal Functions p.4 |
| 3 | VCC | power_in | in | -0.3 to 6 V | 3 to 3.6 V operating; ICC 17 mA max dominant or recessive, 600 uA max standby | Abs. Max. p.6; Rec. Op. Cond. p.6; Driver Electrical Characteristics p.7 |
| 4 | R | logic_out | out | 0 to VCC | receiver output, push-pull; VOH 2.4 V min at -8 mA, VOL 0.4 V max at 8 mA; IO 11 mA abs max | Terminal Functions p.4; Abs. Max. p.6; Receiver Electrical Characteristics p.8 |
| 5 | VREF | analog_out | out | 0 to VCC | VCC/2 reference output, 0.45 to 0.55 VCC at up to 5 uA load (0.4 to 0.6 VCC at 50 uA) | Terminal Functions p.4; Description p.2; Device Control Characteristics p.9 |
| 6 | CANL | logic_io | io | -4 to 16 V | CAN bus low; abs max -4 to 16 V, transient -25 to 25 V through 100 Ohm; dominant 0.5 to 1.25 V, recessive 2.3 V typ; operating -2 to 7 V common mode; short-circuit 250 mA; ESD 16 kV HBM | Terminal Functions p.4; Abs. Max. p.6; Rec. Op. Cond. p.6; Driver Electrical Characteristics p.7 |
| 7 | CANH | logic_io | io | -4 to 16 V | CAN bus high; abs max -4 to 16 V, transient -25 to 25 V through 100 Ohm; dominant 2.45 V min to VCC, recessive 2.3 V typ; VOD dominant 1.5 to 3 V; ESD 16 kV HBM | Terminal Functions p.4; Abs. Max. p.6; Driver Electrical Characteristics p.7 |
| 8 | RS | analog_in | in | 0 to VCC | mode select: 0 V high speed, 0 to 100 kOhm to GND slope control, 0.75 VCC or above standby; no abs max printed for this pin (recommended 0 to VCC) | Terminal Functions p.4; Rec. Op. Cond. p.6 |
