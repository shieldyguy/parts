# AMS1117-3.3 — 1 A LDO linear regulator, fixed 3.3 V output, SOT-223

- datasheet: datasheet.pdf — Advanced Monolithic Systems, "DS1117" (no revision letter or
  date printed anywhere in the document body; PDF metadata records CreationDate 2009-08-27,
  fetched 2026-09-09 from advanced-monolithic.com/pdf/ds1117.pdf)
- package: SOT-223 (3 leads + tab), confirmed against part.json footprint
  SOT-223-3_L6.5-W3.4-P2.30-LS7.0-BR
- supply pin: 3 (VIN)
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

Pin numbering agrees between symbol and datasheet for pins 1-3: part.json's filed symbol
gives 1=GND, 2=VOUT, 3=VIN; the datasheet's PIN CONNECTIONS section for the "3 PIN
FIXED/ADJUSTABLE VERSION" (p.1) gives the same: 1-Ground/Adjust, 2-VOUT, 3-VIN. The
datasheet's SOT-223 text only names those three leads — it never separately labels the
package tab as a numbered pin. The symbol's pin 4 (VOUT, opposite side) is the tab; this
is not a disagreement, but it is also not spelled out for SOT-223 in so many words: the
same datasheet page shows the TO-252 package with an explicit "TAB IS OUTPUT" annotation,
and part.json's SOT-223 footprint places pad 4 (the large tab pad) on the same row as pad
2 (VOUT), matching the standard AMS1117 SOT-223 construction where the tab is bonded
internally to VOUT. So pin 4 = VOUT (tab) is confirmed by cross-package convention and
footprint geometry, not by an explicit SOT-223 pin-4 label in the datasheet text.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | GND/ADJ | ground | - | 0 V | Ground return for the fixed-voltage device; the ADJ function is unused on a fixed part (no external resistor divider) | Pin Connections p.1 |
| 2 | VOUT | power_out | out | 3.3 V typ (3.201-3.399 V min/max, tested at VIN=4.8V) | Output cap doubles as frequency compensation: "the addition of 22 µF solid tantalum on the output will ensure stability for all operating conditions." The datasheet gives no numeric minimum-ESR spec and never discusses ceramic-only (low-ESR) instability — it recommends a tantalum value, not an ESR floor. The design's 220 µF electrolytic + 10 µF ceramic + 100 nF stack comfortably exceeds the stated 22 µF tantalum reference point, but its ESR is not checked against anything in this document | Output Voltage table p.2; Application Hints "Stability" p.4 |
| 3 | VIN | power_in | in | 15 V abs max | Recommended (VIN-VOUT) differential 1.5-12 V for the spec'd line/load-regulation numbers. Dropout (VIN-VOUT) is spec'd only at IOUT=0.8A: typ 1.1 V, max 1.3 V (Note 4: "Dropout voltage is specified up to 0.8A load. For currents over 0.8A dropout will be higher"). There is no separate 500 mA dropout number in this datasheet — only the 0.8A point is tested; 500 mA dropout is expected to be lower than the 0.8A figure but is not a spec here. Output current is rated 1 A (Features p.1). Current limit at (VIN-VOUT)=1.5V: min 900 mA, typ 1100 mA, max 1500 mA, so a 500 mA peak load sits well inside the guaranteed current-limit floor | Abs. Max. Ratings p.2; Electrical Characteristics (Dropout Voltage, Current Limit) p.3; Features p.1 |
| 4 | VOUT (tab) | power_out | out | 3.3 V typ, same node as pin 2 | Tab is the thermal path and ties to VOUT (see numbering note above). Junction-to-case, all packages: 15°C/W. SOT-223 package abs-max θJA = 90°C/W, footnoted "with package soldering to copper area over backside ground plane or internal power plane φJA can vary from 46°C/W to >90°C/W depending on mounting technique and the size of the copper area." Thermal Considerations (p.5) separately states junction-to-tab 15°C/W, tab-to-ambient as low as 30°C/W, total junction-to-ambient as low as 45°C/W with adequate board copper; Table 1 tabulates 55-80°C/W across copper-area cases (1/16" FR-4, 1 oz. copper) | Abs. Max. Ratings p.2; Electrical Characteristics p.3; Thermal Considerations p.5, Table 1 |
