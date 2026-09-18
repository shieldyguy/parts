# 1SMA4756A — 47 V 1 W zener, SMA

- datasheet: datasheet.pdf — Shandong Jingdao Microelectronics, 1SMA4728A thru 1SMA4777A, dated 2016.10 (no revision letter printed; LCSC copy)
- package: SMA (DO-214AC), 2-terminal
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

The datasheet's pinning table numbers pin 1 cathode, pin 2 anode (p.1), as the filed symbol does.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | C | passive | - | 44.9 to 49.8 V reverse (zener) | VZT 44.9/47/49.8 V at IZT 5.5 mA; IZM 20 mA max zener current; ZZT 80 Ohm max; IR 1 uA max at VR 35 V; PD 1 W at Tc 75 C, derated to 0 at 150 C (fig.1) | p.1 Absolute Maximum Ratings, fig.1; p.2 1SMA4756A row |
| 2 | A | passive | - | 1.2 V max forward | the return terminal; forward VF 1.2 V max at IF 200 mA | p.1 Absolute Maximum Ratings |

Junction and storage -55 to +150 C (p.1). Marking 756A (p.2).
