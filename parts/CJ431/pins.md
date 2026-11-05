# CJ431 — JCET adjustable shunt reference (TL431 type), 2.5 V Vref, SOT-23

- datasheet: datasheet.pdf — JCET CJ431/CD431, Rev M, October 2017
- package: SOT-23 (CJ431 pinout: 1 REF, 2 K, 3 A; the CD431 SOT-23 swaps REF and K)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Revision is the "M,Oct,2017" in the page footer. The text layer is garbled (non-embedded fonts); pinout and ratings read from the rendered pages.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | R | analog_in | in | - | reference input, regulates the cathode so REF sits at Vref 2.5 V (2.475 to 2.525 V); no voltage abs max printed, Iref range 0.05 to 10 mA abs max; Iref 4 uA max in operation | Pin Connections p.1; Abs. Max. Ratings p.2; Electrical Characteristics p.2 |
| 2 | K | passive | - | 36 V abs max | cathode, VKA 36 V; IKA -100 to +150 mA continuous abs max; 1 to 100 mA working, IKA(min) 1.0 mA max; PD 300 mW (SOT-23) | Pin Connections p.1; Abs. Max. Ratings p.2 |
| 3 | A | ground | - | 0 V | anode, the reference ground | Pin Connections p.1 |
