# RK09L1140A2U — Alps 9 mm rotary pot, 10k

- datasheet: datasheet.pdf — Alps Alpine metal-shaft rotary potentiometer catalog, RK09L ("9型金属轴铰接型") section, pp.304-309 and p.343; no revision or date printed in the catalog itself — LCSC2304140030 is the LCSC upload filename id (pdf.lcsc.com), not an Alps document number
- package: through-hole, 3 electrical terminals (1, 2, 3) + 2 frame/mounting lug pads (both stamped pin 4)
- supply pin: none
- extracted: 2026-09-09
- footprint origin: the shaft's centre (10/3, `parts origin`), from p.307 outline No.2, the PCB mounting-hole drawing: on the lug line midway between the two lug slots (11.3 mm over), 7.5 mm from the pin row. Pins at y +7.5, lugs at y 0, x +-4.75; the filed silk arc (r 3) is centred on it too.

This exact MPN is a named row in the standard product table (p.306):
single-gang, Vertical-mount, 平轴 (flat shaft), L1 = 20 mm, no center detent
(中央定位: 无), 10 kΩ, resistance law 1B, outline drawing No.2 (p.307,
"1 轴单联 Vertical type RK09L1140").

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | TERM.1 | passive | - | 10 kΩ ±20% end-to-end (term.1–3) | Track end. Wiper sits at this end at 0% on the "Term.1 → Term.3" rotation-travel graph; the outline drawing's "Shaft shown in full C.C.W position" reference corresponds to this end | p.306 (総阻値/tolerance), p.309 (graph), p.307 (outline) |
| 2 | WIPER | passive | - | 0.05 W rated power; 50 V AC / 10 V DC max applied voltage | Center terminal, matches expected pin-2 wiper. Resistance law = 1B ("code B" in the ordering legend) | p.306 (law=1B), p.304 (0.05 W), p.306 (voltage) |
| 3 | TERM.3 | passive | - | 10 kΩ ±20% end-to-end (term.1–3); end resistance 20 Ω max (R≤10kΩ) | Wiper moves toward this end as the shaft is turned clockwise — 100% on the "Term.1 → Term.3" rotation-travel graph (x-axis runs Term."1" at 0% to Term."3" at 100%) | p.309 (graph axis), p.304 (end resistance) |
| 4 | FRAME | nc | - | - | Two mounting/bushing pads, both numbered 4; metal case tab for the M9×0.75 threaded bushing and panel bracket, not part of the resistive element | p.306 (footprint, two "4" pads), p.307 (outline, M9×0.75 bushing) |

Other specs, all device-level (not tied to a single pin):

- Total resistance tolerance: ±20% (p.306, 主要规格)
- Max applied voltage: 50 V AC / 10 V DC (p.306)
- Rated power: 0.05 W (p.304, 额定功率 — applies across the RK09L family
  at every resistance value)
- Full rotation angle: 300° ±5° (p.306)
- Rotational torque: 2 to 25 mN·m (p.306)
- Operating life: 15,000 cycles (p.306)
- Operating temperature: −10°C to +70°C (p.306)
- Insulation resistance: 100 MΩ min @ 250 V DC (p.304)
- Withstand voltage: 300 V AC for 1 minute (p.304)
- Solder terminal heat: hand iron 350°C max, 3 s max, 1 time; dip 260±5°C,
  5±1 s, 2 times max (p.343)

## Taper (resistance law 1B) — read carefully

Per the standard product table (p.306), RK09L1140A2U's resistance law is
**1B**. The catalog's ordering-code legend (p.309) maps the law codes to
application, not to a "linear"/"audio" label in words:

- Code **B** (spec 1B) — "音质用及通用" = tone-control and
  general-purpose use. This is the law our part uses.
- Code **V** (spec 3B) — "音量用" = volume-control use, plotted on the
  same graph explicitly labeled "V(vol.control)(3B)". This is Alps' own
  dedicated audio/volume-taper law, and it is a **different part number**
  from RK09L1140A2U.
- Code **A** (spec 15A) and code **C** (spec 15C) are two further laws
  shown on the same graphs, neither called out for volume use.

So: **RK09L1140A2U (law 1B) is the general/tone-use law, not the
volume-specific law Alps sells (3B/"V")** — that is stated directly by the
p.309 legend. Whether 1B is specifically "linear" in the strict sense is
**not printed in words anywhere in this catalog excerpt** — the excerpt
only gives the code-to-application mapping and an unlabeled percent/percent
curve (p.309), not a numeric table of the curve. Treating 1B as linear
follows Alps' widely-known A/B/C taper convention (A = audio, B = linear,
C = reverse-audio) used across their other RK-series datasheets, but that
equivalence is inferred from outside this document, not read off it.

**Board-review flag:** the same MPN (1B) is called out for use as both a
pitch control and a volume control. Per Alps' own p.309 legend, 1B is the
general/tone-use law and 3B ("V", vol.control) is the law Alps designates
for volume applications — if a log/audio response is wanted at the volume
pot, this part number is the wrong law by Alps' own classification and a
3B-suffixed RK09L1140 variant should be checked for stock instead.
- footprint: the two frame lugs are both pad 4, one piece of metal: the footprint says duplicate_pad_numbers_are_jumpers yes, so KiCad does not ask for a track between them (10/4).
