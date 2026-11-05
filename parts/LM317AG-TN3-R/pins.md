# LM317AG-TN3-R — UTC 1.2 to 37 V adjustable 1.5 A positive regulator, TO-252

- datasheet: datasheet.pdf — UTC LM317A, doc QW-R101-026.G (Rev G, read from the doc-number suffix UTC uses for its revision letter), copyright 2015
- package: TO-252 (TN3, pin assignment ADJ O I; tab is output)
- supply pin: 3 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.
Symbol: the datasheet numbers VOUT as pin 2 (the clipped center lead, tied to the tab); the filed symbol has no pin 2 and puts OUT on pin 4, the tab. Electrically the same node; rows follow the symbol's numbers.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | ADJ | analog_in | in | - | adjust; sits VREF 1.20-1.30 V below OUT; IADJ 100 uA max; no abs max printed for the pin | Ordering info p.1; Elec. Char. p.3 |
| 3 | VIN | power_in | in | 40 V abs max | input; the rating is the VIN-VOUT differential, 40 V max (no absolute VIN rating printed); PD internally limited; theta-JA 103 °C/W (TO-252) | Ordering info p.1; Abs. Max. Ratings p.3; Thermal data p.3 |
| 4 | OUT | power_out | out | 1.2 to 37 | adjustable output, VOUT = 1.25 V x (1 + R2/R1) typ; IO(MAX) 1.5 A min at VIN-VOUT 15 V, 0.3 A at 40 V; needs 4.5 mA minimum load typ; datasheet pin 2 (tab) | Ordering info p.1; Features p.1; Elec. Char. p.3 |
