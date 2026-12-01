# KT-0603R — KENTO red 0603 LED, 625 nm

- datasheet: datasheet.pdf — KENTO KT-0603R spec, Revision A.0 (LCSC copy, LCSC1810231112)
- package: 0603 (1.6 x 0.8 mm). Pin 1 = anode, pin 2 = cathode, as the filed symbol (part.json: 1 A, 2 K). Opposite numbering from FC-1608G1-520.
- supply pin: none
- extracted: 2026-08-30

Drafted by Claude from the datasheet, 2026-08-30; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 2 | K | passive | - | 5 V abs max reverse | VR 5 V; IF 25 mA max continuous, 60 mA pulsed (0.1 ms, 1/10); Pd 40 mW; Vf 1.8-2.4 V (2.0 typ) at 20 mA, so a 1 k from 5 V gives about 3 mA | abs max table §4, electro-optical §5 |
| 1 | A | passive | - | - | anode | §4 |

## Brightness (Chris, 2026-12-01)

Seen on the OnBoard hub's RUN LED: 1 k from 3.3 V (about 1.3 mA) is "way too bright". About
100 uA is plenty for an indicator that is only looked at. This is this LED's number, not a rule
for others. Resistor for 100 uA: about 15 k from 3.3 V, 33 k from 5 V (Claude's estimate: Vf near
1.7 V at that current; the datasheet gives Vf only at 20 mA).
