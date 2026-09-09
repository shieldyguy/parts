# TL072CDT — ST dual low-noise JFET op amp

- datasheet: datasheet.pdf — **TI document standing in for the ST part.** ST's own datasheet (st.com/resource/en/datasheet/tl072.pdf) could not be reached from this environment after several retries (direct curl, HTTP/1.1, WebFetch — all timed out with no TCP response); no ST PDF mirror served a real PDF either (lcsc.com and alldatasheet.com both returned HTML viewer pages, not the file). Using Texas Instruments **SLOS080W**, "TL07x Low-Noise JFET-Input Operational Amplifiers," rev. Sept 1978 – revised July 2025, covering TL071/TL072/TL074. Our part (TL072CDT, SOIC-8, D package, C temperature grade, no H suffix) maps to the datasheet's "all other devices" / "TL07xC" rows throughout — the H-suffix rows (TL072H) are a newer die and do not apply.
- package: SOIC-8 (TI "D" package) — matches the filed footprint SOIC-8_L5.0-W4.0-P1.27-LS6.0-BL
- supply pin: 8 (VCC+)
- extracted: 2026-09-09

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT1 | analog_out | out | min ±12 V (typ ±13.5 V) at RL 10 kΩ; min ±10 V at RL ≥2 kΩ — tested at VS = ±15 V; short-circuit to ground is continuous-rated | VOM in datasheet; no old-die swing table is given at low single-supply VS, only at ±15 V — treat as a relative-headroom estimate, not a guarantee at 9 V | §5.8 p.15 (VOM); §5.1 p.10 (short-circuit, abs max) |
| 2 | 1IN- | analog_in | in | abs max (VCC-)-0.5 to (VCC+)+0.5 V; op range (VCC-)+4 to (VCC+)+0.1 V; input current abs max -10 to 10 mA | inverting input; diode-clamped to both rails on new die, current-limited to 10 mA if driven >0.5 V beyond a rail; differential vs 1IN+ abs max VS+0.2 V | §5.1 p.10 (abs max, common-mode & differential & current); §5.3 p.11 (rec. op. cond.) |
| 3 | 1IN+ | analog_in | in | abs max (VCC-)-0.5 to (VCC+)+0.5 V; op range (VCC-)+4 to (VCC+)+0.1 V; guaranteed VCM ±11 V min at VS=±15 V (typ -12 to +15 V) | on a single 9 V supply (VCC-=0, VCC+=9): recommended common-mode range is 4.0 to 9.1 V. The board's 4.5 V input sits inside that range but only 0.5 V above the guaranteed floor — little margin at the bottom of range | §5.1 p.10 (abs max); §5.3 p.11 (rec. op. cond., decisive spec for the 9 V/4.5 V case); §5.8 p.15 (VCM) |
| 4 | VCC- | power_in | in | total VS = (VCC+)-(VCC-) abs max 0 to 42 V; rec. op. 4.5 to 40 V | negative/return supply rail; VCC+ and VCC- need not be equal magnitude, only total VS matters; tied to 0 V (ground) in the board's single-supply use | §5.1 p.10; §5.3 p.11 (footnote 1) |
| 5 | 2IN+ | analog_in | in | same as pin 3 (1IN+) — second channel, matched | on 9 V/4.5 V board condition, same 0.5 V margin above the 4 V guaranteed floor as channel 1 | §5.1 p.10; §5.3 p.11; §5.8 p.15 |
| 6 | 2IN- | analog_in | in | same as pin 2 (1IN-) — second channel, matched | inverting input, channel 2 | §5.1 p.10; §5.3 p.11 |
| 7 | 2OUT | analog_out | out | same as pin 1 (OUT1) — second channel, matched | VOM in datasheet; channel 2 output | §5.8 p.15; §5.1 p.10 |
| 8 | VCC+ | power_in | in | total VS = (VCC+)-(VCC-) abs max 0 to 42 V; rec. op. 4.5 to 40 V | positive supply rail; supply current (both channels combined, quiescent) typ 2.8 mA / max 5.0 mA (1.4/2.5 mA per amplifier x2) | §5.1 p.10; §5.3 p.11; §5.8 p.16 (IQ) |
