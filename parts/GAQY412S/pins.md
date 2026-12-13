# GAQY412S — SUPSiC normally-closed (1 Form B) solid-state relay, 60 V, 0.5 A, SOP-4

- datasheet: datasheet.pdf — SUPSiC GAQY412S, Rev 1.2, Dec 2016
- package: SOP-4, 2.54 mm pitch
- supply pin: none
- extracted: 2026-12-08

Drafted by Claude from the datasheet, 2026-12-08. Pages are the sheet's printed "Page n". The switch between pins 3 and 4 conducts with no LED current and opens when the LED is driven: operate (open) LED current 0.5 typ / 3.0 mA max; recovery (closed again) LED current 0.1 mA min, 0.4 typ, and LED voltage 0.5 V min; the sheet recommends 5 to 30 mA, 7 typ, to hold it open. On-resistance 0.8 typ / 1.5 ohm max; the sheet prints the condition "IF = 5 mA, IL = Max", which reads as carried over from a normally-open part. Off-state leakage 0.1 uA typ at rated load voltage; output capacitance 165 pF typ at 0 V, 1 MHz. Turn-on 0.5 typ / 1.0 ms max, turn-off 0.25 typ / 2.0 ms max at IF 5 mA; the sheet's timing figure does not say which edge is which for a Form B part. Total power 350 mW; isolation 2500 Vrms. The LED side and the switch side are isolated; their limits are relative to their own pins. The symbol's pin names are its numbers.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | in | - | LED anode; IF 50 mA abs max continuous, 500 mA peak (100 Hz, 1 % duty); VF 1.2 typ / 1.4 V max at 10 mA; input power 75 mW | Page 1 pin drawing; Absolute Maximum Ratings, Electrical Characteristics p.2 |
| 2 | 2 | passive | - | 5 V abs max reverse | LED cathode; VR 5 V across the LED | Page 1 pin drawing; Absolute Maximum Ratings p.2 |
| 3 | 3 | passive | - | 60 V abs max | switch terminal (either polarity, AC or DC); load current 0.5 A, 0.6 A peak for 100 ms; output power 300 mW | Page 1 pin drawing; Absolute Maximum Ratings p.2 |
| 4 | 4 | passive | - | 60 V abs max | switch terminal (either polarity, AC or DC) | Page 1 pin drawing; Absolute Maximum Ratings p.2 |
