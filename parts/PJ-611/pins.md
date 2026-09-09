# PJ-611 — HOOYA 6.35 mm switched phone jack

- datasheet: datasheet.pdf — HAOYU (Hong Kong) Ltd, doc HY-WI-32, Rev. B-2, 2008-07-23; drawing model PJ-611 (of the PJ-611/-2/-3/-4/-5 schematic family, p.4)
- package: through-hole, 6 pins (no pin 1)
- supply pin: none
- rating: 30V DC, 0.5A (p.1, item 1); contact resistance 50 mOhm max (p.1, item 3A); insulation resistance 100 Mohm min (p.1, item 3B); dielectric strength 250V AC / 1 min (p.1, item 3C); insertion/extraction force 3-30N (p.2, item 4A); life 5000 actuation cycles (p.2, item 5C)
- extracted: 2026-09-09

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 2 | SLEEVE | passive | - | 30V DC, 0.5A max | hard-wired to the sleeve spring; closed to pin 3 with no plug, opens on insertion | p.4 |
| 3 | SLEEVE NORMAL | passive | - | 30V DC, 0.5A max | terminal contact touching pin 2's spring with no plug; opens on insertion | p.4 |
| 4 | RING | passive | - | 30V DC, 0.5A max | hard-wired to the ring spring; closed to pin 5 with no plug, opens on insertion | p.4 |
| 5 | RING NORMAL | passive | - | 30V DC, 0.5A max | terminal contact touching pin 4's spring with no plug; opens on insertion | p.4 |
| 6 | TIP | passive | - | 30V DC, 0.5A max | hard-wired to the tip spring; closed to pin 7 with no plug, opens on insertion | p.4 |
| 7 | TIP NORMAL | passive | - | 30V DC, 0.5A max | terminal contact touching pin 6's spring with no plug; opens on insertion | p.4 |

## Verifying the prior note

Prior note: "2,3 sleeve; 6 tip; 7 tip normal; 4 ring; 5 ring normal."

The p.4 schematic table (top-left BOM: item 1 = spring, pins 2/4/6, qty 3; item 3 =
terminal, pins 3/5/7, qty 3) draws three identical switch pairs, each a rigid
terminal (odd pin) touched by an arrow-tipped spring contact against a spring
blade (even pin, hard-wired to the actual tip/ring/sleeve conductor): 7 touches
6's spring, 5 touches 4's spring, 3 touches 2's spring (2's spring is drawn as a
flat bar rather than a hook, but is wired and switched the same way). The
tip/ring/sleeve pairing (6/7, 4/5, 2/3) and the tip/ring/sleeve identity
(6=tip, 4=ring, 2=sleeve) match the prior note.

One correction: the note's "2,3 sleeve" reads as if both pins are simply tied
to sleeve together. The drawing shows pin 3 is not a second static sleeve pin —
it is wired through the same kind of spring contact as tip-normal (7) and
ring-normal (5), so pin 3 (SLEEVE NORMAL) is shorted to pin 2 (SLEEVE) only
with no plug inserted, and opens on insertion, exactly like the tip and ring
pairs. No TIP/RING/SLEEVE text labels appear anywhere in the 4-page datasheet;
the naming above follows the pairing plus the standard jack convention that
the note already used.
