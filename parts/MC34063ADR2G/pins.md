# MC34063ADR2G — onsemi 1.5 A step-up/down/inverting switching regulator controller, 3 to 40 V

- datasheet: datasheet.pdf — onsemi MC34063A/D, Rev 23, August 2010
- package: SOIC-8 (D suffix, case 751)
- supply pin: 6 (VCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | SC | passive | - | 40 V abs max | switch collector; VC(switch) 40 V, VCE(switch) 40 V; ISW 1.5 A; IC(off) 100 uA max at 40 V | Fig. 2 p.2; Maximum Ratings p.2; Elec. Char. p.3 |
| 2 | SE | passive | - | 40 V abs max | switch emitter; VE(switch) 40 V (pin 1 at 40 V); VCE(sat) 1.3 V max at 1 A Darlington, 0.7 V max forced beta 20 | Fig. 2 p.2; Maximum Ratings p.2; Elec. Char. p.3 |
| 3 | TC | analog_in | - | - | timing capacitor; fosc 24-42 kHz with CT 1.0 nF; Ichg 35 mA typ, Idischg 220 mA typ; no pin abs max printed | Fig. 2 p.2; Elec. Char. p.3 |
| 4 | GND | ground | - | 0 V (reference) | ground | Fig. 2 p.2 |
| 5 | CII | analog_in | in | -0.3 to 40 | comparator inverting input (feedback); VIR -0.3 to +40 V; Vth 1.21-1.29 V over temperature; IIB -400 nA max | Fig. 2 p.2; Maximum Ratings p.2; Elec. Char. p.3 |
| 6 | VCC | power_in | in | 40 V abs max | supply; 3.0 to 40 V operating; ICC 4.0 mA max; PD 625 mW (SOIC), RthJA 160 °C/W; MC34063A rated 0 to +70 °C ambient | Fig. 2 p.2; Maximum Ratings p.2; Elec. Char. p.3; Features p.1 |
| 7 | IPK | analog_in | in | - | peak current sense, referred to VCC; trips at Vipk(sense) 250-350 mV below VCC; tie to VCC if unused; no pin abs max printed | Fig. 2 p.2; Elec. Char. p.3 |
| 8 | DC | passive | - | 40 V abs max | driver collector; VC(driver) 40 V; IC(driver) 100 mA abs max | Fig. 2 p.2; Maximum Ratings p.2 |
