# LTV-817S-TA1-C — Lite-On phototransistor optocoupler, 5000 Vrms, 4-pin SMD (gull wing)

- datasheet: datasheet.pdf — Lite-On LTV-817 (M, S, S-TA, S-TA1, S-TP) series, spec DS70-2012-0050, Rev B, effective 12/12/2013 (page footers read "Rev.-, September 25, 2013")
- package: OPTO-SMD-4 (LTV-817S outline; S-TA1 is its tape-and-reel form)
- supply pin: none
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. Pages cited as printed in the footer (PDF page is one more).
Symbol: the filed symbol names its pins only 1-4; functions here are from the datasheet's connection diagram.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | Anode | passive | in | - | LED anode; IF 50 mA abs max; VF 1.4 V max at 20 mA; P 70 mW | Outline / connection diagram p.4; Abs. Max. Rating p.7; Elec.-Opt. Char. p.8 |
| 2 | Cathode | passive | in | 6 V abs max reverse | LED cathode; VR 6 V; IR 10 uA max at 4 V | Outline p.4; Abs. Max. Rating p.7; Elec.-Opt. Char. p.8 |
| 3 | Emitter | passive | - | 6 V abs max reverse | phototransistor emitter; VECO 6 V | Outline p.4; Abs. Max. Rating p.7 |
| 4 | Collector | passive | out | 35 V abs max | phototransistor collector; VCEO 35 V, IC 50 mA, PC 150 mW, Ptot 200 mW; CTR 200-400 % at IF 5 mA, VCE 5 V for rank C (the -C suffix), 50-600 % across ranks; VCE(sat) 0.2 V max at IF 20 mA, IC 1 mA; isolation 5000 Vrms | Outline p.4; Abs. Max. Rating p.7; Elec.-Opt. Char. p.8; CTR rank table p.9 |
