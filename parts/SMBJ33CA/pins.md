# SMBJ33CA — 600 W bidirectional TVS, 33 V stand-off, 53.3 V clamp (DO-214AA/SMB)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) SMBJ Series, Rev 1.1 (LCSC copy)
- package: DO-214AA (SMB), 2-terminal, no polarity band
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Bidirectional: either terminal may be the positive one, and the part breaks down the same way
both ways. It never conducts forward the way a unidirectional TVS does.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | 53.3 V max clamping voltage, either polarity; 33 V stand-off; 36.7-40.6 V breakdown at 1 mA | VC 53.3 V at IPP 11.26 A (10/1000 us, non-repetitive, derated above Ta 25 C); VRWM 33 V; IR 5 uA max at VRWM; PPPM 600 W, PM(AV) 5.0 W at TL 75 C; ΔVBR 0.1 % of VBR per C | p.1 Maximum Ratings and Features; p.3 SMBJ33CA row |
| 2 | 2 | passive | - | 53.3 V max clamping voltage, either polarity; 33 V stand-off; 36.7-40.6 V breakdown at 1 mA | the same limits from the other side | p.1; p.3 SMBJ33CA row |

Junction and storage -55 to +150 C; RθJ-L 20 C/W, RθJ-A 100 C/W (p.1). Marking code CM (p.3).
