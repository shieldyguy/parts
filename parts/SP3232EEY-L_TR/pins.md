# SP3232EEY-L/TR — MaxLinear 3.0 to 5.5 V dual RS-232 transceiver, ±15 kV ESD, 235 kbps

- datasheet: datasheet.pdf — MaxLinear (Exar) SP3222E / SP3232E, REV 1.0.3 (Rev 1.0.3)
- package: TSSOP-16 (SP3232E)
- supply pin: 16 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | C1+ | passive | - | - | doubler pump capacitor positive terminal; no pin abs max printed | Table 1 p.5; Fig. 5 p.6 |
| 2 | V+ | power_out | out | -0.3 to 7 | doubler output, about +5.5 V; V+ plus the magnitude of V- 13 V max | Table 1 p.5; Abs. Max. Ratings p.2 |
| 3 | C1- | passive | - | - | doubler pump capacitor negative terminal | Table 1 p.5; Fig. 5 p.6 |
| 4 | C2+ | passive | - | - | inverter pump capacitor positive terminal | Table 1 p.5; Fig. 5 p.6 |
| 5 | C2- | passive | - | - | inverter pump capacitor negative terminal | Table 1 p.5; Fig. 5 p.6 |
| 6 | V- | power_out | out | -7 to 0.3 | inverter output, about -5.5 V; abs max 0.3 V to -7.0 V | Table 1 p.5; Abs. Max. Ratings p.2 |
| 7,14 | T2OUT,T1OUT | analog_out | out | -5.4 to 5.4 | RS-232 driver outputs (T1OUT = 14, T2OUT = 7); ±5.0 V min / ±5.4 V typ into 3 k; abs max ±13.2 V; short circuit continuous, 60 mA max | Table 1 p.5; Abs. Max. Ratings p.2; Elec. Char. p.2 |
| 8,13 | R2IN,R1IN | analog_in | in | -25 to 25 | RS-232 receiver inputs (R1IN = 13, R2IN = 8); ±25 V abs max, ±15 V operating; 3-7 k input resistance; thresholds 0.6 V low / 2.4 V high max at VCC 3.3 V | Table 1 p.5; Abs. Max. Ratings p.2; Elec. Char. p.3 |
| 9,12 | R2OUT,R1OUT | logic_out | out | 0 to VCC | TTL/CMOS receiver outputs (R1OUT = 12, R2OUT = 9); abs max -0.3 V to VCC+0.3 V; VOL 0.4 V at 1.6 mA, VOH VCC-0.6 V at -1 mA | Table 1 p.5; Abs. Max. Ratings p.2; Elec. Char. p.2 |
| 10,11 | T2IN,T1IN | logic_in | in | -0.3 to VCC+0.3 | TTL/CMOS driver inputs (T1IN = 11, T2IN = 10); VIL 0.8 V, VIH 2.0 V at VCC 3.3 V / 2.4 V at 5 V; leakage 1 uA | Table 1 p.5; Abs. Max. Ratings p.2; Elec. Char. p.2 |
| 15 | GND | ground | - | 0 V (reference) | ground; ICC ±100 mA DC | Table 1 p.5; Abs. Max. Ratings p.2 |
| 16 | VCC | power_in | in | -0.3 to 6 | supply, 3.0 to 5.5 V; 1.0 mA max no load | Table 1 p.5; Abs. Max. Ratings p.2; Elec. Char. p.2 |
