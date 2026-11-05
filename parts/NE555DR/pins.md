# NE555DR — TI precision timer, SOIC-8

- datasheet: datasheet.pdf — TI SLFS022H, Rev H, revised June 2010 (NA555/NE555/SA555/SE555)
- package: SOIC-8 (D)
- supply pin: 8 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. NE555 is 0 to 70 C. Pin 1 table is for the D package; the FK pinout on p.1 is different.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | GND | ground | - | 0 V | ground; all ratings are with respect to GND | Pinout p.1; Abs. Max. p.4 note 2 |
| 2 | TRIG | analog_in | in | 0 to VCC | trigger; sets the output high below about 1/3 VCC (1.1 to 2.2 V at VCC 5 V); TRIG current 2 mA max at 0 V; abs max states only the VCC upper bound | Abs. Max. p.4; Electrical Characteristics p.5 |
| 3 | OUT | logic_out | out | 0 to VCC | totem-pole output, sinks or sources 200 mA (225 mA abs max); VOH 12.75 V min at 15 V and -100 mA, VOL 0.25 V max at 10 mA; reaches near VCC only at light load | Abs. Max. p.4; Electrical Characteristics p.5 |
| 4 | RESET | logic_in | in | 0 to VCC | active-low reset, overrides TRIG and THRES; threshold 0.3 to 1 V; -1.5 mA max at 0 V; tie to VCC when unused | Abs. Max. p.4; Electrical Characteristics p.5 |
| 5 | CONT | analog_in | in | 0 to VCC | control voltage, sits at 2/3 VCC open-circuit (9 to 11 V at 15 V); usually 10 nF to GND | Abs. Max. p.4; Electrical Characteristics p.5 |
| 6 | THRES | analog_in | in | 0 to VCC | threshold; resets the output above about 2/3 VCC; 250 nA max input current | Abs. Max. p.4; Electrical Characteristics p.5 |
| 7 | DISCH | logic_od | out | 0 to VCC | discharge, open collector to GND while the output is low; 100 nA max off leakage; not listed in the abs-max input row, taken as VCC max | Function table p.2; Electrical Characteristics p.5 |
| 8 | VCC | power_in | in | 18 V abs max | supply; recommended 4.5 to 16 V; ICC 15 mA max at 15 V output low, no load | Abs. Max. p.4; Rec. Op. Conditions p.4; Electrical Characteristics p.5 |
