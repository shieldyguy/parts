# LSQ976-NR-1 — Super-red (633nm) chip LED, 0603

- datasheet: datasheet.pdf — ams-OSRAM LSQ976 datasheet, Version 1.10, published 2026-01-06 (part marked "Discontinued"; OSRAM prints no formal document/revision code on this sheet, only the version+date shown here)
- package: SMD 0603 (1.6mm x 0.8mm x 0.8mm), colorless diffused resin, 2-pin
- extracted: 2026-08-04; pin rows reconciled with the filed symbol and footprint 2026-11-09 (pin 1 = cathode, was written as anode)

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
| 1 | Cathode | passive | - | 12 V max reverse | Pin 1 is the filed symbol's "-" and the footprint's pad 1 (x = -0.75 mm), the pad the footprint's silkscreen arrow points at; the cathode side carries the cathode mark on OSRAM's drawing, which numbers no pins. Reverse current 10 µA max at VR = 12 V; reverse voltage rated at TA = 25 °C | §Maximum Ratings p.4; §Characteristics p.5; §Dimensional Drawing p.10 |
| 2 | Anode | passive | - | 2.50 V max forward | Pin 2 is the filed symbol's "+" and pad 2 (x = +0.75 mm). VF 2.00 V typ, 2.50 V max at IF = 20 mA; IF 25 mA max continuous at TA = 25 °C, surge 100 mA (t ≤ 10 µs, D = 0.1); on this board ~0.13 mA (see above) | §Maximum Ratings p.4; §Characteristics p.5 |
