# SMBJ75A — 600 W unidirectional TVS, 75 V stand-off, 121 V clamp (DO-214AA/SMB)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) SMBJ Series, Rev 1.1 (the series datasheet, the same document filed with SMBJ33CA; LCSC lists none for C49066956)
- package: DO-214AA (SMB), 2-terminal
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Pin 1 is the cathode: the filed symbol (C49066956) names pin 1 C and pin 2 A, and the package
outline marks the cathode band (p.2). The datasheet itself numbers neither terminal.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | C | passive | - | 121 V max clamping voltage; 75 V stand-off; 83.3-92.1 V breakdown at 1 mA | VC 121.0 V at IPP 4.96 A (10/1000 us, non-repetitive, derated above Ta 25 C); VRWM 75 V; IR 5 uA max at VRWM; PPPM 600 W, PM(AV) 5.0 W at TL 75 C; ΔVBR 0.1 % of VBR per C | p.1 Maximum Ratings and Features; p.3 SMBJ75A row |
| 2 | A | passive | - | 121 V max clamping voltage across the part; 75 V stand-off | the return terminal. Forward, anode positive: VF 3.5 V max at IF 25 A (Note 4, VBR under 200 V); IFSM 100 A for one 8.3 ms half sine, 4 pulses per minute max | p.1 Maximum Ratings and Notes (3)(4); p.3 SMBJ75A row |

Junction and storage -55 to +150 C; RθJ-L 20 C/W, RθJ-A 100 C/W (p.1). Marking code NR (p.3).
