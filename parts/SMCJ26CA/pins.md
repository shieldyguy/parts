# SMCJ26CA — HJC bidirectional 26 V stand-off TVS, 1500 W (10/1000 us), SMC

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) SMCJ Series 1500 W Surface Mount Transient Voltage Suppressors, Rev 2.2
- package: SMC (DO-214AB); filed footprint SMC_L6.9-W5.9-LS8.0-BI
- supply pin: none
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; checked against p.1 (Maximum Ratings), the
SMCJ26A / SMCJ26CA row on p.2 and Fig. 2 and Fig. 4 on p.4. Marking BFE. Hongjiacheng's part,
C19077605.

Stand-off is 26 V either way: the part starts to break down between 28.9 and 31.9 V at 1 mA, so
it does not sit across a rail above 26 V. Clamp and peak current are on the 10/1000 us waveform,
non-repetitive, and derate with ambient above 25 C by Fig. 2 (p.4), a straight line from
100 % at 25 C to 0 at 150 C: 80 % at 50 C, 68 % at 65 C. Breakdown rises about 0.1 % per C (p.1). Capacitance is a typical
curve against breakdown voltage only (Fig. 4, 1 MHz, 50 mVp-p): near 30 V it reads about 1500 pF
at 0 V and about 600 pF at stand-off for a bidirectional part; no figure is tabulated. "Typical
failure mode is short from over-specified voltage or current" (p.1).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | 1 | passive | - | -26 to 26 V working | either terminal to the line; VBR 28.9 to 31.9 V at 1 mA; VC 42.1 V max at IPP 35.7 A; PPPM 1500 W (10/1000 us); IR 1 uA max at 26 V; 6.5 W steady on an infinite heat sink at 75 C lead; RθJL 15 C/W, RθJA 75 C/W typ; TJ -55 to 150 C; ESD 30 kV air and contact | Maximum Ratings p.1; Electrical Characteristics p.2 |
| 2 | 2 | passive | - | - | other terminal; bidirectional, no polarity band | Package Outline note 2 p.2 |
