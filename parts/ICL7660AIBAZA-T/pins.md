# ICL7660AIBAZA-T — Intersil/Renesas CMOS charge-pump voltage converter (inverter), 1.5 to 12 V

- datasheet: datasheet.pdf — Intersil ICL7660S, ICL7660A data sheet FN3179.7 (revision 7), January 23, 2013
- package: SOIC-8 (8 Ld SOIC (N), M8.15)
- supply pin: 8 (V+)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | NC | nc | - | - | no connect on the ICL7660A (BOOST on the ICL7660S) | Pin Configurations p.1 |
| 2 | CAP+ | passive | - | 0 to (V+) | pump capacitor positive terminal; switched between V+ and GND | Pin Configurations p.1 |
| 3 | GND | ground | - | 0 V (reference) | ground; note 5: any terminal above V+ or below GND may cause destructive latchup | Pin Configurations p.1; Abs. Max. Ratings note 5 p.3 |
| 4 | CAP- | passive | - | -(V+) to 0 | pump capacitor negative terminal; switched between GND and VOUT | Pin Configurations p.1 |
| 5 | VOUT | power_out | out | -(V+) to 0 | inverted output, about -V+ unloaded; ROUT 100 ohm max at 20 mA (V+ 5 V), 150 ohm max at 10 mA (V+ 3 V); output short continuous for VSUPPLY up to 5.5 V | Pin Configurations p.1; Abs. Max. Ratings p.3; Elec. Spec. p.3-4 |
| 6 | LV | analog_in | in | (V+)-5.5 to (V+)+0.3 | low-voltage pin, tie to GND for V+ below 3.5 V, open above; abs max -0.3 to V+ +0.3 V when V+ < 5.5 V, V+ -5.5 to V+ +0.3 V when V+ > 5.5 V; current into LV 20 uA max for V+ > 3.5 V | Pin Configurations p.1; Abs. Max. Ratings p.3; Elec. Spec. p.3 |
| 7 | OSC | analog_in | in | (V+)-5.5 to (V+)+0.3 | oscillator control (external cap or clock); same abs max as LV (floor is -0.3 V when V+ < 5.5 V); fOSC 8 kHz typ free running at V+ 3 V | Pin Configurations p.1; Abs. Max. Ratings p.3; Elec. Spec. p.4 |
| 8 | V+ | power_in | in | 13 V abs max | supply; 3.0 to 12 V with LV open, 1.5 to 3.5 V with LV to GND; I+ 160 uA max at 5 V | Pin Configurations p.1; Abs. Max. Ratings p.3; Elec. Spec. p.3 |
