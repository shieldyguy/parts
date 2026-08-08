# LSQ976-NR-1 — Super-red (633nm) chip LED, 0603

- datasheet: datasheet.pdf — ams-OSRAM LSQ976 datasheet, Version 1.10, published 2026-01-06 (part marked "Discontinued"; OSRAM prints no formal document/revision code on this sheet, only the version+date shown here)
- package: SMD 0603 (1.6mm x 0.8mm x 0.8mm), colorless diffused resin, 2-pin
- extracted: 2026-08-04

**Manufacturer note**: this part is made by ams-OSRAM (formerly OSRAM Opto Semiconductors), not Lite-On.
No Lite-On datasheet for "LSQ976-NR-1" was found in searching; every source (Mouser, DigiKey, alldatasheet,
ams-osram.com) attributes this exact part number to ams-OSRAM/OSRAM. Flagging in case the BOM/netlist
manufacturer field is wrong rather than the part number.

Colour: super red, dominant wavelength λdom = 633nm typ (627–639nm range), peak 645nm.

On this board D1 sits across 3.3V through a 10kΩ series resistor. With Vf ≈2.0V typ, that's roughly
(3.3-2.0)/10k ≈ 0.13mA — far below the 20mA characterization point and the 25mA abs max, consistent with
a low-current status/power-indicator LED, not a high-brightness application.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | Anode | passive | - | Vf typ 2.00V, max 2.50V @ IF=20mA | Forward voltage; on this board, current is ~0.13mA (see above), deep below the 20mA test point | §Characteristics p.5 |
| 2 | Cathode | passive | - | IF max 25mA @ TA=25°C; reverse voltage VR max 12V | Cathode side marked per dimensional drawing | §Maximum Ratings p.4; §Dimensional Drawing p.10 |
