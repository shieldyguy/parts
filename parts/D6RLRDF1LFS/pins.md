# D6RLRDF1LFS — C&K D6 round key switch, momentary SPST-NO, red LED, 1.3 N, through hole

- datasheet: datasheet.pdf — C&K D6 SPST Momentary Key Switches, pages D-13 to D-16, revision 20 Oct 20
  (cited below as p.D-13 etc.; PDF pages 1-4)
- package: SW-TH_D6RLRDF1LFS, 6 PC pins: four switch pins on a 5.0 × 5.0 mm square and two LED
  pins 6.2 mm apart on the centre line (p.D-16 illuminated PCB layout, 6 × ø1.2 holes)
- supply pin: none (passive switch plus an indicator LED)
- extracted: 2026-11-02

Drafted by Claude from the datasheet, 2026-11-02; Chris to ratify.

Part number read against How To Order (p.D-14): D6R round, L LED, RD red, F1 1.3 N, LFS RoHS.

Pin numbering: the datasheet's electrical schematic (p.D-16) numbers the switch 1, 2, 3, 4 and
names the LED pins L1 and L2: 1 and 2 are one contact (joined), 3 and 4 the other (joined), the
switch closes 1-2 to 3-4. The filed symbol agrees for 1-4.

LED polarity (corrected 2026-11-02 after a source review): pad 5 (x -3.1 mm, the lead by the
body's flat) is the CATHODE, pad 6 (x +3.1 mm) the ANODE. Evidence: two built open designs put the
cathode at the flat -- shmoergh/moduleur's Brain UI board (through v1.3) and Len42/Synth's
"Switches" board. JLC/EasyEDA's symbol, from which this part was first filed, says the opposite
(anode at 5); that was reversed here. C&K is silent: its datasheet names the LED pins L1/L2 but
does not number the holes on its PCB layout or mark the flat against them. Confidence about 70%,
unverified on a part: check with a meter's diode range on the first part before a board is
ordered. The symbol draws the LED from pin 6 (anode) to pin 5 (cathode); the footprint's silk
diode points to pad 5 and a K sits by it.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | SW_A | passive | - | 35 V DC, 10 mA DC, 0.35 VA max switched (illuminated version) | switch contact A, joined to 2 inside; NO; contact resistance ≤ 200 mΩ; bounce ≤ 10 ms; dielectric 250 V; insulation ≥ 10^8 Ω; life 100 000 operations (F1) | Electrical p.D-13; schematic p.D-16 |
| 2 | SW_A | passive | - | as pin 1 | joined to 1 inside | p.D-16 |
| 3 | SW_B | passive | - | as pin 1 | switch contact B, joined to 4 inside; closes to 1-2 when pressed | p.D-16 |
| 4 | SW_B | passive | - | as pin 1 | joined to 3 inside | p.D-16 |
| 5 | LED_K | passive | - | not published | red LED cathode, the lead by the body's flat (polarity: see above, ~70%, unverified on a part). C&K publishes no forward voltage, forward current or reverse rating for the D6 LED (pp.D-13 to D-16); a red indicator LED is about 1.8-2.2 V; treat 20 mA continuous as the ceiling and measure Vf on a part | p.D-16; not in datasheet |
| 6 | LED_A | passive | - | as pin 5 | red LED anode (polarity: see above) | built designs (above); not in datasheet |

Operating temperature -20 to 60 °C (illuminated), IP40, operating force 0.8-1.8 N (F1), travel
0.4-0.8 mm (p.D-13). Minimum spacing between button centres 12.7 mm (p.D-13).
