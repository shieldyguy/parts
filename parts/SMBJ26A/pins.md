# SMBJ26A — 600 W unidirectional TVS, 26 V stand-off (DO-214AA/SMB)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng (HJC) SMBJ Series, Rev 1.1 (undated on the sheet;
  LCSC copy dated 2023-12-28 in its upload filename)
- package: DO-214AA (SMB), 2-terminal
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

Datasheet does not number its two terminals — the package drawing (p.2, Package Outline
Dimensions) marks only a physical "Cathode Band (For uni-directional products only)" on one
end. The filed symbol (part.json) numbers pin 1 = K (cathode), pin 2 = A (anode); no conflict
to flag since the datasheet gives no competing numeric scheme, only the band mark. For this
use — cathode to the 12-24 V rail, anode to GND — the cathode is the terminal that blocks in
normal operation and clamps on a positive surge; the anode is the forward-conducting terminal.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 26 V stand-off; 28.9-31.9 V breakdown; 42.1 V clamp at 14.25 A pulse | VRWM 26 V; VBR min/max 28.90/31.90 V at IT = 1 mA; VC(max) 42.1 V at IPP 14.25 A (10/1000 us pulse, non-repetitive, derate above Ta=25C per Fig.2); IR 5 uA max at VRWM; PPPM 600 W max (10/1000 us, device-level) | p.2 Electrical Characteristics table, SMBJ26A row; p.1 Maximum Ratings (PPPM) |
| 2 | A | passive | - | 3.5 V max forward drop at 25 A; 100 A surge (8.3 ms half-sine, non-repetitive) | VF < 3.5 V at IF=25A, unidirectional only (Note 4, VBR<200V case); IFSM 100 A, 8.3 ms single half sine wave, duty <=4 pulses/min (Note 3) | p.1 Maximum Ratings table & footnotes (3)(4) |
| * |  | passive | - | -55 to 150 C junction/storage | TJ, TSTG rating; RthJ-L 20 C/W, RthJ-A 100 C/W | p.1 Maximum Ratings table |

Downstream buck is rated 40 V abs max: VC(max) here is 42.1 V at the full 14.25 A/600 W pulse,
2.1 V over that 40 V ceiling. Worth flagging back to the board task rather than silently
filing — the part clamps close to but not under the buck's absolute maximum at rated surge.
