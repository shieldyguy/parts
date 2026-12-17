# WP424IDT — Kingbright T-1 (3 mm) cylindrical flat-top LED, high efficiency red diffused, through hole

- datasheet: datasheet.pdf — Kingbright WP424IDT, Spec No DSAF2535 / 1101009424, Rev V.11A, 02/03/2021, 5 pages (JLC's copy)
- package: through hole, 2 leads at 2.54 mm. Pin 1 = anode, pin 2 = cathode, as the filed symbol (part.json: 1 A, 2 K). The cathode is the shorter lead (p.1: shorter by 1.5 ±1 mm).
- supply pin: none
- extracted: 2026-12-17

Drafted by Claude from the datasheet, 2026-12-17.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 2 | K | passive | - | 5 V abs max reverse | VR 5 V; IF 30 mA max DC, 160 mA peak (1/10 duty, 0.1 ms); Pd 75 mW; Vf 1.9 V typ, 2.3 V max at 10 mA; reverse current 10 uA max at 5 V | abs max table p.2, electrical / optical table p.2 |
| 1 | A | passive | - | - | anode | p.1 |

High efficiency red (GaAsP/GaP), dominant 617 nm, peak 627 nm at 10 mA. Iv 6 mcd typ, 2 mcd min
at 10 mA (the selection guide's starred second row, 4 typ and 1.2 min, is the same intensity
measured to CIE127-2007); viewing angle 140 deg. Operating and storage -40 to +85 C; junction
125 C max. ESD threshold 8000 V HBM.

## Body and mounting (p.1; tolerance ±0.25 unless noted)

Lens 3.0 dia, flat top; flange 3.4 dia. Flat top to flange base 6.0 mm (lens 4.8 above the
flange). Resin can stand up to 1.0 mm below the flange base around the leads (6.5 ±0.5 from the
flat top). Leads 0.5 mm square (+0.25 / -0.1), 2.54 apart where they leave the package, 27 mm min
long. Each lead carries a stopper, 0.7 mm max wide; on JLC's model it is 2.8 to 3.8 mm below the
flange base (the datasheet draws it and does not dimension where).
Recommended board layout: 2 holes 0.9 dia at 2.54.

The footprint is JLC's with its pads changed to the datasheet's hole: 1.6 mm round lands on
0.9 mm holes (JLC's were 1.2 on 0.8), by `parts pad`. Pad 1 (anode) at x = -1.27, pad 2
(cathode) at x = +1.27.

The 3D model is JLC's STEP, red as it came. Its own origin is the centre of the flange base. It is
filed standing on its lead stoppers, flange base 3.8 mm above the board, centred on the pads
(offset 0, 0, 3.8): Kingbright's mounting figures on p.4 rest the stoppers on the board. JLC's
automatic seat had put the body 0.73 mm off the pad line; that is corrected. A board that stands
the LED on a spacer of height H states its own offset 0, 0, H for that reference
(`pcb models BOARD MAP`).

Soldering (p.2, p.5): through-hole LEDs are not reflowed; wave 260 C max, hand iron never on the
lens; leads bent no closer than 3 mm to the lens base. p.4: use a stand-off or a spacer to hold
the LED above the board.
