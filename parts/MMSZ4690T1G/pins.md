# MMSZ4690T1G — onsemi 5.6 V low-current Zener, specified at 50 uA, 500 mW, SOD-123

- datasheet: datasheet.pdf — onsemi MMSZ4xxxT1G Series, MMSZ4678T1/D Rev. 11, March 2017 (LCSC copy)
- package: SOD-123 (CASE 425 style 1): pin 1 cathode, pin 2 anode, cathode at the band (p.1). part.json (LCSC C152307) names pin 1 C and pin 2 A. They agree.
- supply pin: none
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

This series is specified at IZT = 50 uA, not 5 mA, which is why it is picked where a Zener sits
on a few tens of microamps.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | C | passive | - | 5.32 to 5.88 V | breakdown at IZT 50 uA: VZ 5.32 min / 5.6 nom / 5.88 max at IZT 50 uA, TL 30 C; IR 10 uA max at VR 4 V. Typical VZ temperature coefficient about +1.7 mV/C at 5.6 V (Figure 1, typical, -55 to +150 C, read off the curve) | Electrical Characteristics table p.3; Figure 1 p.4 |
| 2 | A | passive | - | - | forward VF 0.9 V max at IF 10 mA; PD 500 mW on FR-5 at TL 75 C, derate 6.7 mW/C; RθJA 340 C/W | Electrical Characteristics header p.3; Maximum Ratings p.1 |

Junction and storage -55 to 150 C (Maximum Ratings p.1). ESD class 3, over 16 kV HBM (Features p.1).
