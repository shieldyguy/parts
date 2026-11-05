# DS1302Z+T&R — Maxim trickle-charge timekeeping chip (RTC), 3-wire serial, SO-8 150 mil

- datasheet: datasheet.pdf — Maxim DS1302, Rev 120208
- package: SOIC-8, 150 mil (Z suffix; the 208 mil S package is a different body)
- supply pin: 1 (VCC2)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Commercial grade (0 to 70 C). part.json's description reads DS1302ZN+ (the industrial grade) though the folder and MPN are DS1302Z+T&R; the pinout and ratings are the same.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| * |  | logic_in | in | -0.5 to 7 V | abs max, any pin to ground | Abs. Max. Ratings p.10 |
| 1 | VCC2 | power_in | in | 7 V abs max | primary supply; 2.0 to 5.5 V; powers the chip when above VCC1 + 0.2 V; ICC2T 81 uA max at 5 V timekeeping | Pin Description p.4; Rec. DC Op. Conditions p.10; DC Characteristics p.10 |
| 2 | X1 | analog_in | in | -0.5 to 7 V | 32.768 kHz crystal, CL 6 pF, ESR 45 kOhm max; or external 32.768 kHz drive here with X2 floating | Pin Description p.4; Table 1 p.5 |
| 3 | X2 | analog_out | out | -0.5 to 7 V | crystal; float when X1 is driven externally | Pin Description p.4 |
| 4 | GND | ground | - | 0 V | ground | Pin Description p.4 |
| 5 | CE | logic_in | in | -0.5 to 7 V | chip enable, high for a transfer; 40 kOhm typ pulldown; VIH 2.0 V min to VCC+0.3, VIL 0.8 V max at 5 V; hold low until VCC above 2.0 V | Pin Description p.4; Rec. DC Op. Conditions p.10; CE and Clock Control p.6 |
| 6 | I/O | logic_io | io | 0 to VCC2 | serial data, push-pull when reading, high-Z while CE low; 40 kOhm typ pulldown; VOH 2.4 V min at -1 mA, VOL 0.4 V max at 4 mA (VCC 5 V); survives -0.5 to 7 V | Pin Description p.4; DC Characteristics p.10 |
| 7 | SCLK | logic_in | in | -0.5 to 7 V | serial clock; 40 kOhm typ pulldown; must be low when CE rises | Pin Description p.4; CE and Clock Control p.6 |
| 8 | VCC1 | power_in | in | 7 V abs max | backup supply (battery or supercap, trickle-chargeable through 2, 4 or 8 kOhm and one or two 0.7 V diodes); 2.0 to 5.5 V; ICC1T 1 uA max at 5 V | Pin Description p.4; DC Characteristics p.10 |
