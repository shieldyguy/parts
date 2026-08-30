# FC-1608G1-520 — NationStar green 0603 LED, 520 nm

- datasheet: datasheet.pdf — NationStar FC-1608G1-520 spec sheet, form FGH/BD-0053.01-21B (LCSC copy, LCSC2311221735)
- package: 0603 (1.6 x 0.8 mm). Pin 1 = cathode, pin 2 = anode, as the filed symbol (part.json: 1 K, 2 A).
- supply pin: none
- extracted: 2026-08-30

Drafted by Claude from the datasheet, 2026-08-30; Chris to ratify.

RETIRED (Chris, 8/30): the JLC footprint's polarity reads backwards
against the part, and the keys-mini seed put its nets on swapped pads.
Use KT-0603R — the house LED, basic stock.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | K | passive | - | 5 V abs max reverse | VR 5 V; IF 20 mA max continuous, 50 mA pulsed (0.1 ms, 1/10); Pd 72 mW; Vf 2.3-3.6 V (3.0 typ) at 5 mA, so a 1 k from 5 V gives about 2 mA | abs max and electro-optical tables p.1 |
| 2 | A | passive | - | - | anode | p.1 |
