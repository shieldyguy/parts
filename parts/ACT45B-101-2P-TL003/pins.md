# ACT45B-101-2P-TL003 — TDK automotive common-mode choke, 2 lines, 100 uH, 4.5 x 3.2 mm

- datasheet: datasheet.pdf — TDK ACT45B type catalog, cmf_automotive_signal_act45b_en, Rev 20221024 (the catalog's date code; LCSC copy)
- package: SMD 4-pad, 4.5 x 3.2 mm. Circuit diagram p.3: one winding 1-4, the other 2-3,
  no polarity. A line enters on 1 and leaves on 4; its partner enters on 2 and leaves on 3.
- supply pin: none
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,4 | W1 | passive | - | 50 V max rated; 150 mA max | winding 1; 2.0 ohm max DC; 100 uH typ common mode at 100 kHz, 5.8 kohm typ (2 kohm min) at 10 MHz; stray inductance 0.20 uH | p.1 Characteristics table, ACT45B-101 row; p.3 circuit diagram |
| 2,3 | W2 | passive | - | 50 V max rated; 150 mA max | winding 2, the same | p.1; p.3 |

Operating -40 to +150 C (p.3). AEC-Q200; TDK lists CAN-BUS as its application (p.1).
