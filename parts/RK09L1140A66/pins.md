# RK09L1140A66 — Alps 9 mm rotary pot, 10k, 12.5 mm shaft

- datasheet: ../RK09L1140A2U/datasheet.pdf — Alps Alpine RK09L catalog section, pp.304-309 and p.343, filed with RK09L1140A2U (the same catalog pages; this folder has no copy of its own); no revision or date printed — LCSC2304140030 is the LCSC upload id, not an Alps document number
- package: through-hole, 3 electrical terminals (1, 2, 3) + 2 frame/mounting lug pads (both stamped pin 4)
- supply pin: none
- extracted: 2026-10-21

Drafted by Claude from the catalog filed with RK09L1140A2U, 2026-10-21; Chris to ratify.

This MPN is a named row in the standard product table (p.306): single-gang,
Vertical type, flat shaft (平轴), L1 = 12.5 mm, no center detent, 10 kΩ,
resistance law 1B, outline drawing No.2 -- the same drawing, terminals and
law as RK09L1140A2U, which differs only in its 20 mm shaft. The filed
part.json (LCSC C470447) agrees: 10 kΩ ±20 %, 10 V, 50 mW.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | TERM.1 | passive | - | 10 V max applied, DC; 50 V AC | Track end; the wiper sits here at 0 % on the Term.1 → Term.3 travel graph. 10 kΩ ±20 % end to end (1-3) | p.306 (spec table, product row), p.309 (graph) |
| 2 | WIPER | passive | - | 10 V max applied, DC; 50 V AC | 0.05 W rated power across the element; law 1B is Alps' tone/general-use law, not its volume law (3B) | p.306 (law 1B), p.304 (0.05 W), p.309 (law legend) |
| 3 | TERM.3 | passive | - | 10 V max applied, DC; 50 V AC | Wiper moves toward this end turning clockwise; end resistance 20 Ω max | p.309 (graph axis), p.304 (end resistance) |
| 4 | FRAME | nc | - | - | Two mounting lug pads, both numbered 4, one piece of metal (the bushing frame); not part of the resistive element | p.306, p.307 (outline No.2) |

Device-level, from p.306: rotation 300° ±5°, torque 2 to 25 mN·m, life
15,000 cycles, -10 to +70 °C. Insulation 100 MΩ min at 250 V DC, withstand
300 V AC for 1 minute (p.304). Hand solder 350 °C max, 3 s, once (p.343).
