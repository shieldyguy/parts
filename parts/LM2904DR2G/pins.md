# LM2904DR2G — dual op-amp, single-supply, 3–32 V

- datasheet: datasheet.pdf — onsemi LM358/D Rev. 36, September 2024 (covers LM258/LM358 family and LM2904/LM2904A/LM2904E/LM2904V/NCV2904; LM2904DR2G is the plain LM2904, -40 to +105°C, per the Ordering Information table p.10)
- package: SOIC-8 (D suffix, Case 751)
- supply pin: 8 (VCC)
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,7 | OUT/A, OUT/B | analog_out | out | 0.02 to 3.3 V min | Not rail-to-rail. VOH min 3.3 V, typ 3.5 V at VCC=5 V, RL=2 kΩ, TA=25°C; VOL max 20 mV, typ 5 mV at RL=10 kΩ. Source current (IO+) min 20 mA typ 40 mA at VID=+1.0 V, VCC=15 V; sink current (IO-) min 10 mA typ 20 mA at VID=-1.0 V, VCC=15 V. Output short-circuit protected, ISC 40-60 mA. | Electrical Characteristics (LM2904/LM2904E col.) p.5 |
| 2,3,5,6 | -IN/A, +IN/A, +IN/B, -IN/B | analog_in | in | -0.3 to 32 V | Absolute max input voltage (VICR abs max, Note 1) is independent of VCC — input must not go more than 0.3 V below VEE/GND, but either input can go to +32 V without damage regardless of supply voltage (Note 8, p.5). Differential input voltage abs max (VIDR) is ±32 V. Recommended operating common-mode range for correct amplifier function is 0 to VCC-1.7 V (VICR, guaranteed 0 to 28.3 V at VCC=30 V, TA=25°C; 0 to 28 V over Thigh/Tlow). Input bias current IIB: typ -45 nA, max -250 nA (TA=Thigh to Tlow). Input offset current IIO: typ 5.0 nA, max 50 nA. | Maximum Ratings p.3; Electrical Characteristics (LM2904/LM2904E col.) + Note 8 p.5 |
| 4 | VEE/GND | ground | in | 0 | Tied to system ground in single-supply use (this design: 5 V single supply). In split-supply operation VCC/VEE abs max is ±16 Vdc each (Maximum Ratings, Power Supply Voltages row). | Maximum Ratings p.3; Figure 1 p.2 |
| 8 | VCC | power_in | in | 32 | Single-supply abs max. This design runs VCC=5 V, well inside range; recommended operating range is 3.0 to 32 V (Features, p.1). Split-supply abs max is ±16 V (see pin 4 note). | Maximum Ratings p.3 |
