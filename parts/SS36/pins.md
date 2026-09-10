# SS36 — MDD 60 V 3 A Schottky rectifier, SMA

- datasheet: datasheet.pdf — MDD SS32 thru SS3200, Rev 2024A5
- package: SMA (DO-214AC)
- supply pin: none
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 60 V | cathode. VRRM = VDC = 60 V (Maximum Ratings table, SS36 column). IF(AV) 3.0 A avg, single-phase half-wave 60 Hz resistive/inductive load. IFSM 80 A, 8.3 ms single half sine-wave surge (JEDEC method). VF 0.70 V max at IF = 3.0 A — SS36 is its own curve in this table (Fig.3 groups SS32-SS35 / SS36 / SS38-SS310 / SS3150-SS3200 separately). IR 0.5 mA at TA = 25 °C, 5 mA at TA = 125 °C, at rated VDC blocking voltage (SS32-SS36 group). Filed symbol numbers pin 1 = K, pin 2 = A (part.json) — matches SS34's filed symbol in this library. This filing replaces an earlier HJC SS36 filing (LCSC C7420367) that numbered the terminals the other way (pin 1 = A, pin 2 = K); the library now holds only this one SS36 (MDD, LCSC C16015), so the HJC numbering no longer applies to anything named SS36 here. | Maximum Ratings and Electrical Characteristics table, p.1; Fig.3, p.2 |
| 2 | A | passive | - | - | anode. Two-terminal part; polarity marked by the cathode color band on the package, not by pin number. | Features / Mechanical Data, p.1 |
