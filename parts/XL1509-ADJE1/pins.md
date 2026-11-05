# XL1509-ADJE1 — XLSEMI 2 A 150 kHz 40 V buck converter, adjustable (1.23 V FB), SOP-8

- datasheet: datasheet.pdf — XLSEMI XL1509, Rev 2.0 (no date printed)
- package: SOP-8 (pins 5-8 GND)
- supply pin: 1 (VIN)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. VIN 4.5 to 40 V operating. The sheet rates the switch pin -0.3 V to Vin, tighter than the catch diode's forward drop at turn-off; use a low-VF Schottky.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VIN | power_in | in | -0.3 to 45 V | supply, 4.5 to 40 V operating; bypass to GND with a large low-ESR cap (220 uF/50 V in the test setup); Iq 10 mA max, 200 uA max shut down | Figure 2 / Table 1 p.2; Abs. Max. Ratings p.5; DC Parameters p.7 |
| 2 | OUT | power_out | out | -0.3 to VIN | switch node (internal PNP switch to VIN), to inductor and Schottky; VCE(sat) 1.4 V max at 2 A; current limit 4 A typ; 150 kHz (127 to 173); 100 % max duty | Figure 2 / Table 1 p.2; Abs. Max. Ratings p.5; DC Parameters p.7 |
| 3 | FB | analog_in | in | -0.3 to VIN | feedback from the output divider, regulates to 1.23 V (1.193 to 1.267 V) | Table 1 p.2; Abs. Max. Ratings p.5; XL1509-ADJ Electrical Characteristics p.6 |
| 4 | ON/OFF | logic_in | in | -0.3 to VIN | enable, low (or floating) = on, high = off; thresholds 0.8 V (on) / 1.4 V (off); 15 uA max at 2.5 V | Table 1 p.2; Abs. Max. Ratings p.5; DC Parameters p.7 |
| 5-8 | GND | ground | - | 0 V | ground; route outside the diode-to-output-cap loop; RthJA 100 C/W (SOIC8) | Figure 2 / Table 1 p.2; Abs. Max. Ratings p.5 |
