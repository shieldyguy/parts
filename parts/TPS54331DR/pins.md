# TPS54331DR — TI 3 A 28 V-input 570 kHz step-down converter with Eco-mode, SOIC-8

- datasheet: datasheet.pdf — TI SLVS839B, revised October 2008
- package: SOIC-8 (D)
- supply pin: 2 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. VIN 3.5 to 28 V operating; reference 0.8 V.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | BOOT | passive | - | 38 V abs max | bootstrap, 0.1 uF required from BOOT to PH; BOOT-PH 8 V abs max; BOOT source current 100 mA | Terminal Functions p.4; Abs. Max. Ratings p.2 |
| 2 | VIN | power_in | in | -0.3 to 30 V | input supply, 3.5 to 28 V operating; UVLO 3.5 V; 9 A abs max; 110 uA typ non-switching, 1 uA shutdown | Terminal Functions p.4; Abs. Max. Ratings p.2; Rec. Op. Cond. p.3; Electrical Characteristics p.3 |
| 3 | EN | logic_in | in | -0.3 to 5 V | enable: float to enable (internal pull-up current 1 uA, plus 3 uA hysteresis above threshold), below 1.25 V disables; threshold 1.25 typ / 1.35 V max; a resistor divider from VIN sets the input UVLO; 100 uA source abs max | Terminal Functions p.4; Abs. Max. Ratings p.2; Electrical Characteristics p.3 |
| 4 | SS | analog_in | in | -0.3 to 3 V | slow start, capacitor to GND sets the output rise time; 2 uA charge current; 200 uA sink abs max | Terminal Functions p.4; Abs. Max. Ratings p.2; Electrical Characteristics p.3 |
| 5 | VSENSE | analog_in | in | -0.3 to 3 V | feedback, inverting input of the gm error amp; regulates to 0.8 V (0.772 to 0.828 V); 10 uA source abs max | Terminal Functions p.4; Abs. Max. Ratings p.2; Electrical Characteristics p.3 |
| 6 | COMP | analog_out | out | -0.3 to 3 V | error amp output, compensation network to GND; +/-7 uA drive; 100 uA sink abs max | Terminal Functions p.4; Abs. Max. Ratings p.2; Electrical Characteristics p.3 |
| 7 | GND | ground | - | 0 V | ground | Terminal Functions p.4 |
| 8 | PH | power_out | out | -0.6 to 30 V | switch node, source of the internal high-side MOSFET, to inductor and catch diode; swings about -0.6 V (diode) to VIN; -5 V for 10 ns transients; current limit 3.5 A min, 5.8 A typ; 9 A abs max; 570 kHz | Terminal Functions p.4; Abs. Max. Ratings p.2; Electrical Characteristics p.3 |
