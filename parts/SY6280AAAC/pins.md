# SY6280AAAC — Silergy SY6280A, 5.5 V 2 A current-limited power switch, no output discharge, SOT23-5

- datasheet: datasheet.pdf — Silergy "SY6280/SY6280A" application note Rev1.0C
- package: TSOT-23-5 as filed (the datasheet's SOT23-5, 2.9 x 1.6 mm, 0.95 mm pitch). Pinout p.2: 1 OUT, 2 GND,
  3 ISET, 4 EN, 5 IN, as the filed symbol and footprint number them.
- version: the ordering table (p.1) lists SY6280AAC and SY6280AAAC, both SOT23-5. The ordering code is
  SY6280□(□□)□, so SY6280AAAC is the **SY6280A**, top mark QW (p.2): **no output discharge** (p.1 "SY6280A:
  No output discharge function"; RDIS 120 Ω is "SY6280 Only", p.4; the SY6280A block diagram p.3 has no
  discharge FET). JLC's feature text ("Output discharge function") is the SY6280's, not this part's.
- supply pin: 5 (IN)
- extracted: 2026-12-02

Drafted by Claude from the datasheet, 2026-12-02; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT | power_out | out | -0.3 to 6 V abs max; 0 to 5.5 V recommended | Switched IN through 63 mΩ typ (VIN 5 V). Decouple with 10 µF. No body diode: reverse blocked **only while disabled** ("OUT can be forced higher than IN at shutdown", p.1; p.7). While enabled it conducts both ways. No discharge on the A version. | p.1, p.2, p.4, p.7 |
| 2 | GND | ground | - | 0 V | Ground; θJC case position | p.2, p.2 note 2 |
| 3 | ISET | analog_in | - | -0.3 to 6 V abs max | RSET to GND sets the limit: ILIM (A) = 6800 / RSET (Ω). ILIM 0.75 / 1 / 1.25 A at RSET 6.8 kΩ only (±25 %); ILIM(min) 0.4 A typ (the smallest settable). No tolerance stated at other RSET; the p.5 chart reads about 0.6 A at 11 kΩ. In overcurrent the switch holds a constant current (no foldback) until thermal shutdown, then cycles (p.7). | p.2, p.4, p.5, p.7 |
| 4 | EN | logic_in | in | -0.3 to 6 V abs max; 0 to 5.5 V recommended | Active high. VEN(H) rising 2 V (listed as min), VEN(L) falling 0.8 V max; IEN 1 µA max at 5 V. "Do not leave it floating." | p.2, p.4 |
| 5 | IN | power_in | in | -0.3 to 6 V abs max; 2.4 to 5.5 V recommended | UVLO 2.3 V max, 0.1 V hysteresis. ISHDN 0.2 / 1 µA (disabled, open load), IQ 38 µA (enabled). Decouple with 10 µF; p.7: an output short rings IN without it, and a transient past the 6 V abs max "could destroy the internal circuitry". | p.2, p.4, p.7 |

Package and protection: PD 0.6 W at 25 °C, θJA 200 °C/W (JEDEC 51-3 low-conductivity board), θJC 130 °C/W, TJ
150 °C abs max, -40 to 125 °C operating (ambient -40 to 85 °C). Thermal shutdown 130 °C, 20 °C hysteresis, auto
restart (p.2, p.4, p.7). TON 130 µs, TOFF 20 µs (RL 10 Ω, COUT 1 µF, p.4). The sheet has no short-circuit response
time and no reverse-leakage figure.
