# Brief — rdco (eight-voice resonant DCO)

The name is a placeholder; Chris names it.

**State (11/15, late: placed, the copper started; the newest entry, the ones below are older).**

*The board* (`2026-11-15-rdco/kicad/rdco.kicad_pcb`, pictures in `docs/pictures/`):
- 210 x 100 mm (was 180: a voice drafts to 34 x 38 mm), four layers (GND on In1, +3V3 on In2;
  the chain's own default would have made VREF a plane: 165 pads against +3V3's 160, but a
  plane is 800 pF on a follower rated for 1 nF), M3 ears left and right. 531 parts, all placed,
  no overlap. **The layout agent signed the placement** (`sh ../review.sh pcb kicad/rdco.kicad_pcb`).
  Its one note: each voice's TLV9064 bypass capacitor stands 7 to 10 mm from the two supply
  pins it bridges (they are on opposite sides of the package, with the LM13700 against one side);
  closer needs the core re-spaced.
- Odd voices in the bottom row, even voices in the top row turned 180 degrees, so each pair
  faces the resonance LM13700 it shares, in the band between the rows. Voice 1 was drafted once
  (`pcb propose --block V1`, about its TLV9064; the search stopped at its 240 s cap) and its
  arrangement copied onto the other seven with `docs/repeat.py` (poses turned with each root;
  propose drafts in words that do not turn). The eight are the same part for part. The four RES
  blocks the same way from RESA.
- VREF, VTOP, VRS and LEVEL2's capacitor stand together in the middle of the voice field, so
  each reference is a short tree to four columns and not a 190 mm run from the MCU side.
  `class REF 16` for them, `class PWR 20` for the cell, boost and 5 V rails, `class AN 12`.
- dsp-g474 side: CN2, J3 and H1 where that board has them. J1 on the left edge, its parts
  seated beside it by hand (the USB block's draft takes U3 as its root and pulled J1 inboard).
  The crystal sits on PF0/PF1 (my first root spot left it 13 mm away).
- Placement lines relaxed in the circuit file, each marked with its date and reason: six a
  voice that `pcb report` showed cannot be easy runs in this arrangement (the second OTA
  output is on the far side of the LM13700 from the quad op amp; the house SVF block uses a
  dual, whose inputs are on both sides), then five a voice and two on the board at the chain's
  near gate. They are a few mm each and left to the router. What Chris's eye would do instead:
  place the voice core by hand, or let the search run past its cap.
- **Copper: one pass, complete; graded; the copper look has not ruled**: `chain-4layer.sh` with
  `FAN='U1 U4 U74 U75 U76 U78 U79 U80'` and `PLANES='GND:In1.Cu +3V3:In2.Cu'` (run 2,
  `build/pcb/route-2/`, 4110 s). With the chain's own fan-out list the SOT-23-8 op amps were
  fanned too and their stubs blocked 66 near runs (run 1 stopped at the gate); with the list
  above the gate passes. The chain ended "every step clean": 381 near runs, 234 easy runs,
  the USB pair, then KRT's route. On the project board now (`pcb keep`: `routed-1`; the placed
  board is `sections-placed`): **387 of 387 nets complete, KiCad's DRC 0 errors**, 10134
  tracks, 1287 vias, GND poured on F.Cu, In1 and B.Cu, +3V3 on In2.
  The grade (routing.md step 15), read properly the second time:
  - check_connected: all nets fully connected. KiCad DRC: 0 errors. check_drc: clean.
    check_orphan_stubs: none.
  - board_score: blocking 0 with `docs/widths-floor.json`, each net's floor. My first reading
    put the class widths there, which are what the tracks are drawn at, not floors: +5V, BAT
    and VBOOST are at 20 mil throughout; VBUS 70 of 87 mm (two 7 mm necks into the USB-C
    pads); VREF 1275 of 1281 mm at 16 mil; LEVEL2 362 of 390; VRS 461 of 469; VTOP 275 of 279
    (`pcb widths`).
  - check_weird: its 10 counted findings are cleanup's snap legs, the reason routing.md
    accepts; the 482 via ends off centre are advisory. check_complete is INCOMPLETE for that
    reason alone.
  - The house lines `pcb drc` could not print (it crashes in `house.solder_heat` on this
    file's `transform`), read by calling its functions one at a time. planes: it names 28 of
    160 +3V3 pads as having no via within its 1.5 mm reach. Measured, every one of the 160 has
    a +3V3 via within 2.5 mm; the voices' op amp and LM13700 supply pins have theirs at 1.67
    and 1.64 mm, 0.15 mm past the line's reach. The 283 mm of +3V3 on the outer layers is the
    pad-to-via stubs of 138 vias. **Not a finding.** (I first reported this as the op amp's
    pin being fed from the LM13700's by track; that was an inference from a picture taken
    before the plane vias were laid, and it was wrong: Chris saw it in KiCad.) cleanup: 0
    staircases, 247 detours left for the copper look. ground: the function raises on this
    file too; the chain's own count was 225 ground vias, 20 pads served through copper.
  - The copper look did not rule: its packet (four layers for every block region) was still
    rendering after 30 minutes and I stopped it.
  Nothing in the grade asks for a second pass. The board as it stands is complete (every net,
  DRC clean). The house gates still open are the sheet's sign-off and the copper look.

*The sheet* (`kicad/rdco.kicad_sch`, handed over unsigned): netlist agrees; the drafter went over
the open tiles three times (12 of 39 fresh; it calls 8 of 32 beautiful). What it found on the
eight voice tiles, fixed on the voice's own sheet (`2026-11-15-rdco-voice`) and the board's
sheet rebuilt from it each time: the converter drawn far from the core it feeds; the LEVEL
flag's wire doubling back; a reference symbol on a flag; the parked follower alone at the top;
one of the four reset switches away from the other three. Each look of a voice tile names a
different thing next, so I stopped there. The rest are text and label positions on the
board's own and the dsp-g474's tiles, listed by `sch status .`. No `pcb fab` until it is signed.

*Tools findings, not fixed here (tools is Chris's):*
- `pcb put "lock J1"` raises StopIteration on this KiCad's board file (footprints carry
  `transform`; the lock code looks for `at`).
- `pcb put --lines` and propose's take run about 15 s a line on this board (4 MB), so a 44-part
  block takes 12 minutes to take; `pcb report` 3 minutes.
- The chain's fan-out list (`pcb info --chain`) takes every part at 0.65 mm pitch, 8-pin op
  amps included, and their stubs then block the near gate that follows.

*Simulation, on the board's voice (`RDCO_CORE=33`, `sh run_all33.sh`, results in
`2026-11-13-resonant-dco/evidence/results33`):*
- Requirement 3: 6.7 Hz to 16.3 kHz; 1/Q from -0.008 to 0.73 with the resonance source's
  resistor at 10k (was 20k: 0.36). On the board.
- Requirement 4: `sim/system33.cir`, the board's shared VREF follower, VRS, VTOP, LEVEL2 and
  two mixers. Worst voice 0.221 % THD; the other voices 74 dB or more under a voice's own
  fundamental. The path is the TLV9002 follower's output impedance. For Chris: each voice
  parks one TLV9064 section as a follower of VREF; made that voice's own VREF it would take
  the path away (not done: it changes the reviewed core).
- The timers at the board layer's 160 MHz (`mcu/note_table_dsp.h`): worst case 0.12 cents.
- Tolerances (12 units, every part drawn, the rail 3.2 to 3.4 V, 0 to 50 C, three notes
  each): worst THD 0.279 %; the servo reported lock in 35 of 36 (the other sat at 0.279 %
  when its 24 steps ran out). The first run lost every unit over 40 C to my op amp model's
  clamp diode, not the circuit: held at 27 C now.
- Temperature, nominal parts, 13 notes at 0 and 50 C: 25 of 26 lock at 0.13 to 0.55 %.
  **Note 127 at 50 C does not**: the converter needs more than the frequency DAC's top code
  (3695) for 12.5 kHz when hot, and the servo runs out (THD 3.3 %). By arithmetic, the
  converter's scale resistor at 430 ohm (470 now) brings both ends inside at 50 C; not
  changed and not run. Requirement 1 holds on every note at 27 C (`req1_sine_all`).
- The quick rerun (`sh run_all33.sh quick`) passes everything but `offset33.py`, whose
  failing corners are the two both-integrators-at-4-mV cases (11 of 13 hold).
- Sketches (11/16): `audio/sketch.py` renders a patch in seconds from the voice's own equations
  (two integrators, damping, a reset), with the board's four controls and ranges: vowels (three
  voices reset together, each ringing at one formant), struck pings and bars (a voice reset once
  and left to ring), strikes speeding up into a pitch. Not the circuit. Checked against it: at
  two resonant settings the formula follows the simulated circuit to 2.4 % rms over a period,
  and the vowel "a" from three simulated voices (`audio/core33/7_vowel_a_e.wav`) matches the
  formula's to 0.9 dB a harmonic on average, 3.4 dB at worst. `audio/render.py` now steps past
  a code pair ngspice stalls on (one resonance code, counted).
- Sound: `audio/core33/` (`RDCO_CORE=33 python3 audio/render.py 1 2 5`): the sine, the notes
  and levels, the eight voices. A4 reads 440.00 Hz, 0.18 % THD to 20 kHz; a line at -92 dB
  beside it is the renderer stitching pieces that each start unsettled, not the voice
  (requirement 5's own run finds nothing above -127 dB). The resonance sweeps
  and the glide (3, 4, 6a, 6b) stopped on a piece ngspice would not run and are not rendered
  on this core; `audio/` holds them from the 11/13 core.

**State (11/15).** No sheet yet. The circuit is proven in simulation on ±6 V
rails with a stand-in exponential converter (`2026-11-13-resonant-dco/`: README,
WALKTHROUGH, `sh run_all.sh`). The cloud session now has tools, kicad (Braid
10.99, `bootstrap.sh`: every line ok) and parts side by side, plus dsp-g474,
lakehouse-dsp and legs read-only. Today's finding: the house already has this
circuit's pieces as 3.3 V blocks, and the exponential converter is one of them.
Next: Open 1 and 2 from Chris; meanwhile the firmware's servo and the real
converter closed around the new core, then the sheet.

**State (11/15-16, the sheet and the board started).** Chris: "finish the schematic and get the
layout going", having read the Robbie skill and what it references.
- The voice (`2026-11-15-rdco-voice`): the resonance OTA moved out to a pair block
  (`2026-11-15-rdco-res`, one LM13700 for two voices), TLV9002 hold followers in place of a
  TLV9061 (one BOM line fewer), 1k on each output, placement lines. 82 of 84 pin-blocks rules,
  three drafter rounds (`design/review.sh`, the tools' own sch_review from a shell). Signed: RBT,
  OUT. Open, the drafter's words, all drawing: CORE two junction dots close on S1/S2; FHOLD the
  U9A label inside the feedback loop; LVL the LEVEL label's wire doubles back; PARK and QSRC the
  unit number sits on the + sign (the TLV9064 symbol); QSRC QE is two flags, not one wire;
  RBB/RLB/RLT the ground symbol and VCC wire on the 3157's top and bottom pins.
- The board (`2026-11-15-rdco`): `compose.py` writes `docs/rdco.txt` from the dsp-g474's own
  circuit file and drawing, eight pasted voices, four RES pairs, REF, VTOP, LVL2, six
  multiplexers, crystal, mixer into the codec's free LLIN/RLIN (odd voices left, even right),
  charger-tp4056, boost-ap3012-oled revalued to 4.44 V, a Schottky onto +5V, cell sense, and the
  MCU pins from `mcu/pins_dsp.py`. 635 part lines, 519 parts. One sheet (sch does not build
  pages yet): staged in `build/sch`, netlist agrees on 381 nets, not promoted: no tile of the
  board is signed, and the dsp-g474's own tiles fail rules written after they were signed.
- The review (process 5) is running on the circuit file: `review-2026-11-15-opus.md` when back.
- The board: seeded with `--open` beside the staged sheet (`build/sch/rdco.kicad_pcb`, the open
  tiles in seeded-open.txt), four layers, 180 x 100 mm, M3 ears left and right. Down so far:
  CN2 and J3 on the top edge where the dsp-g474 has them (so a dock's cables reach as before),
  H1 at its dsp-g474 spot, J1 on the left edge. Nothing else is placed until the review is back.

## The review (11/16, `2026-11-15-rdco/review-2026-11-15-opus.md`): not ready for a board as it stood

Applied in `compose.py` and the voice, the sheet rebuilt:
- 1 (blocking) the boost's nSHDN straight to BAT; the block's 100k left the pin under its threshold.
- 2 (blocking) the reservoirs' low plates rest on VRS, a 100 ohm / 10 uF copy of VREF; on VREF
  they were about 16 uF on a follower rated for 1 nF. Not simulated with TI's op amp model.
- 3 220 ohm at each DAC pin ahead of its multiplexer; a strobe now moves a hold capacitor 13 %
  of the way, so a control voltage follows its DAC with about 0.3 ms. Not benched.
- 4 4.7k (was 22 ohm) from the chip's op amp 4 into LEVEL2's 10 uF.
- 5 the cell comes in through powerin-lipo-pfet; the charger's own connector is gone.
- 6 the charger's PROG 3.9k: about 280 mA. 14 its VBUS capacitor 1 uF.
- 7 VDDA, VREF+ and the two reference dividers on +3V3A, behind a ferrite and 10 uF.
- 10 each resonance OTA takes BP from before the voice's 1k. 15 five BOM lines saved.
Not applied:
- 16 resetting BP with one shorting switch instead of a reservoir to LEVEL2 (16 parts, DAC4 and
  a pin saved). It fixes BP's reset level at VREF; requirement 2 says the MCU sets the level the
  integrators reset to. Chris's call.
- 8, 9, 11, 12, 13, 17: notes for the firmware and bring-up, in the review.

**For Chris, from the review:**
1. Should the board ever be off? With a cell in, the boost runs: about 0.2 A until the cell's
   protection cuts it. A slide switch in BAT, the `softpower-fet` block, or always on?
2. Is every cell a protected pouch on a JST-PH with pin 1 +, and what capacity? It sets the
   charge current (280 mA now).
3. Only USB VBUS charges the cell, and on cell power the boost also feeds J3 pin 1 (a chain or
   an unpowered dock gets about 4.1 V). Wanted on both counts?

## Rulings (11/15-16, mine, the board)

- Four layers. The reason: 519 parts, a QFN-32 codec and an LQFP-64, millivolt signals at 24
  OTA inputs beside eight timers' edges; ground and +3V3 as planes, never routed.
- 180 x 100 mm, a first size: the courtyards add to 5900 mm2. To be fitted once placed.
- The dsp-g474's placement is not copied. `pcb put` refuses it: it predates the standoff ruling
  (10/24). Its connectors keep their places on the top edge; its blocks are proposed again.
- J1 (USB-C) moves to the left edge: its dsp-g474 edge is mid-board here. H1 is a vertical
  header and stays. (An L-shaped outline would keep J1; the outline verb draws rectangles.)
- The MCU stays the dsp-g474's STM32G473RCT6 (C529361): the G474's pinout without HRTIM, which
  nothing here uses. The 11/13 brief says G474.
- No hardware mute and no MCU control of the boost: both pins freed.
- The boost makes 4.44 V, under USB's 4.7 V and a dock's 5 V, so either wins when present and
  the cell only carries the board alone. On the cell J3 pin 1 gives a chain about 4.1 V.
- The mounting hole footprint (KiCad's MountingHole_3.2mm_M3) is filed in the parts library's
  GS.pretty: this machine has no stock KiCad libraries and `pcb outline --ears` asked for it.

**State (11/15, night).** Chris: "carry on!" (the brief's two opens stand as I
read them). Since the entry below:
- The pin map that keeps the dsp-g474's twenty pins passes its check
  (`2026-11-13-resonant-dco/mcu/pins_dsp.py`): 47 of 52 used, five free.
- One voice is a circuit file and a staged sheet: `2026-11-15-rdco-voice/`
  (`docs/rdco-voice.txt`, 68 part lines; `sch build` draws it and its netlist
  agrees with the circuit on 41 nets). Blocks: CORE, RES, the four reset
  switches, EXPO (pasted `expo-ss-3v3`, R15 62k and R16 470), LVL, QSRC, FHOLD.
  No tile is reviewed; the reset tiles are cramped and two labels overlap.
- `parts` main is merged into the work branch: the block library needs its
  newer part records (TLV9002's supply unit).
- Evidence on the 3.3 V core (`evidence/results33/`), rerun after a fault in my
  own decks (they did not start settled; `tools/bench.py` now cuts a pre-roll)
  and with the reset as it now stands (below): requirement 1 on all 128 notes,
  0.14 to 0.54 % (worst 0.21 % up to note 108; the top octave carries the reset's kick); requirement 2, the sine within 0.09 mV and a ringing pair within
  3.4 mV, settled in 22 % of the pulse; requirement 5, nothing between the
  harmonics above -124 dB; requirement 6, output period equal to the timer's
  to 0.0004 cents. The LM13700 offset walk: ten of thirteen cases hold at the
  full level, integrator 2 at +4 mV would not simulate with these values (it
  held at 0.17 % with the earlier ones), and two of the four double corners
  still defeat the servo.
- The reset as it stands: nothing on the summing nodes, 1 uF reservoirs. A
  2.2 nF from each summing node to VREF did cut the switches' kick from 280 mV
  to 24 mV, but it loaded the op amp: resetting a ringing pair then rang and
  stopped 30 to 54 mV short. Without it that reset lands within 1 mV in
  400 ns, and the kick (about 50 ns at each edge, all of it above 20 kHz) is
  why note 127 reads 0.54 % with every harmonic counted. Still to be settled
  on a bench or with TI's model: how a real TLV9064 takes that kick.
- Still not rerun on this core: requirements 3 and 4, tolerances, temperature,
  leakage, the sound files.

**State (11/15, later).** The voice is on the house core and Chris's converter
in simulation, with the firmware's servo closed around it unchanged
(`RDCO_CORE=33` runs the 11/13 scripts on it; reports in
`2026-11-13-resonant-dco/evidence/results33/`).
- The core (`sim/voice33.inc`): LM13700 into TLV9064 integrators about VREF on
  one 3.3 V rail, the wave 0.82 to 2.46 V with 0.8 V of room each side.
- The reset is a flying capacitor: a 100 nF reservoir sits charged between the
  level DAC and VREF, and for the pulse two 74LVC1G3157 lay it across the
  integrator capacitor. In the sine nothing moves. (Turning the integrator
  into an inverting amplifier for the pulse overloads the op amp.) A 2.2 nF
  from each summing node to VREF takes the switches' charge until the op amp
  answers: without it each edge kicks the outputs 280 mV, with it 24 mV.
- The converter (`sim/expo_ss.inc`): expo-ss-3v3 as legs simulates it, with
  the two knobs its plan names turned, R1 62k and R11 470. Note 0 to note 127
  is 0.43 to 2.91 V of CV, 291 DAC codes an octave.
- Requirement 1 (`req1_sine_all.txt`): all 128 notes lock from 6 % off,
  0.15 to 0.22 % THD, and ngspice needed no retries.
- The LM13700's offset (`offset33.txt`): either integrator at the ±4 mV limit
  holds at the full 0.8 V level (0.08 to 0.25 %), where the 11/13 core failed.
  Both at the limit together: one corner holds, two still defeat the servo
  (nothing is on a rail any more; it is the servo's thresholds), one would not
  simulate.
- Found with the real converter: it has a temperature coefficient the stand-in
  did not, about 0.33 % of its exponent a degree, so away from 27 °C the
  starting code is up to a third of an octave out at the ends of the keyboard
  and the servo catches 6 %. The firmware needs a coarse step first: run the
  voice's timer at a quarter of the pitch and time one turn of the pair with
  the comparator it already has. Not written, not tested.
- Not yet rerun on this core: requirements 2 to 6, tolerances, temperature,
  leakage, the sound files. The 11/13 results for those are on the old core.

**Who asked.** Chris. 11/13: the brief copied at the top of
`2026-11-13-resonant-dco/README.md` (six requirements, simulation only). 11/15:
"grab my shieldyguy/tools, parts, and kicad ... so we can whip this bad boy up.
we're going to make it compatible with the g474 dsp board from lakehouse."

**What it is.** Eight analog voices on one STM32G474. Each voice is a
state-variable filter's two integrators that a timer resets once a period to
levels a DAC sets. The timer holds the pitch exactly; a DAC sets how fast the
pair turns (through the exponential converter) and another how much it loses.
Turned once a period with no loss, the reset finds the pair where it would have
put it and the output is a sine. Nothing analog holds that tuning, so the
firmware measures each voice with two comparators and trims the two DAC codes.

**Required** (11/13, unchanged). 1 synced sine under 1 % THD with the sync
counted. 2 the MCU resets the integrators and sets the level. 3 the MCU controls
frequency and resonance. 4 eight voices, one MCU. 5 zero aliasing. 6 pitch
within 1 cent on every MIDI note. Fixed then: one LiPo cell, 3.0 to 4.2 V; an
STM32G474; parts from the library; the exponential converter is Chris's.

**Compatible with dsp-g474: my reading (Open 1).** The board carries the
dsp-g474's MCU side unchanged, so its board layer (`board.sh`: console, codec,
SAI, buoy chain, USB-MIDI, USB audio, limiter) runs on it as is and the DCO is
an instrument. Same core block, same pins, same two cable connectors, so it
mates with a dock exactly as dsp-g474 does. The voices take the pins left over.

Pins dsp-g474 holds (`dsp-g474/design/2026-10-06-dsp-g474/docs/dsp-g474.txt`):
PA3 PB10 PB9 PC1 PB5 (SAI1 MCLK, SCK, FS, SD_A, SD_B), PC8 PC9 (I2C3),
PC10 PC11 (USART3, console on STDC14 14/13), PC12 PD2 (UART5, LINK),
PA11 PA12 (USB), PC5 (VBUS_SENSE), PC7 (RUN LED), PA13 PA14 PB3 (SWD, SWO),
PB8 (BOOT0), PG10 (NRST). Nineteen of the LQFP-64's 52 I/O.

**Connectors and their mates.**
- CN2 AUDIO, S6B-ZR C265070, the DSP's pinout exactly: 1 GND, 2 OUT_L,
  3 OUT_R, 4 GND, 5 IN_R, 6 IN_L. Mate: the dock's AUDIO cable.
- J3 LINK, S4B-ZR C485354, an UP port: 1 +5V, 2 TX, 3 RX, 4 GND. Mate: the
  dock, or a buoy chain. Straight cables.
- J1 USB-C C2765186 with USBLC6 and the B5819W: DFU and USB-MIDI.
- H1 STDC14 C3975190: SWD, SWO, console.
- The cell: connector not chosen (Open 2).

**Mechanics.** dsp-g474 is 50 x 52.5 mm, two layers, four M3 ears on the left
and right edges (61 mm over the tabs). Eight voices are about 300 parts, so
this board is larger; outline and whether it keeps the dsp-g474's hole pattern
are open.

**Layers and floors.** Not chosen. Four layers is likely and the reason would
be: millivolt signals at 24 OTA inputs beside eight timers' edges and a codec.

**Loads.** From the 11/13 simulation: about 0.44 W in the analog and 45 mA in
the MCU. To be restated once the rails are settled.

## Rulings (11/15, mine, each for Chris to overturn)

- **The voice moves onto the house 3.3 V blocks.** `svf-lm13700-3v3` runs the
  LM13700 on one 3.3 V rail about VREF by putting each integrator capacitor in
  a TLV9002's feedback: the OTA output sits at VREF and the swing is on the op
  amp. Taking that core removes the ±6 V rails, the boost converter and the
  charge pump, the followers and the 3 MΩ regeneration resistor. It also cures
  the one requirement the 11/13 design fails: with VREF at mid-rail there is
  room on both sides of the wave for the LM13700's offset. What it costs: the
  11/13 evidence was got on the other core and has to be rerun; the integrator
  op amp is the 10 MHz TLV9064, not the TLV9002; each integrator needs two
  switches and a reservoir capacitor to reset to a level (four 74LVC1G3157 a
  voice where the 11/13 design had two).
- **The exponential converter is `expo-ss-3v3`** (EXPOSS in
  `legs/design/2026-09-19-legs/sim/env500/exposs.lib`), one a voice, its IOUT
  into both ABC pins tied as the SVF block has them. CV 0 to 3.3 V, 14 octaves,
  ceiling about 850 µA.
- **The DACs run from VDDA and VREF is VDDA/2** (`vref-tlv9002-3v3`), so the
  converter's law is a ratio and the rail's value drops out. The 11/13 design
  used the chip's 2.048 V reference.
- **A crystal.** dsp-g474 runs from HSI16, good to 1 %; one cent is 0.058 %.
  16 MHz on PF0/PF1, PLL to the board layer's 160 MHz, and the note table is
  redone for 160 MHz (it was 170).
- Blocks to paste, by `sch blocks`: stm32g474rbt3-core, prog-stdc14,
  usb-c-esd-5v, ldo-ldl1117-3v3, codec-nau88c22, svf-lm13700-3v3 (per voice,
  revalued), expo-ss-3v3 (per voice), mux-tmux1308, rate-sel-lvc1g3157 (the
  reset switch), vref-tlv9002-3v3, powerin-lipo-pfet, charger-tp4056.

## Open

For Chris (none of these stops the work; each is his call):
1. **What "compatible" means** and **power**: I went on with my readings (this board is a
   dsp-g474 with eight voices, pin for pin on the MCU side; the cell goes through a boost onto
   that board's +5V rail). The other reading of compatible: a separate board that plugs into a
   dsp-g474's LINK and AUDIO-in.
2. The review's three questions above (a power switch; the cell and its capacity; charging
   only from USB and the boost feeding J3 pin 1) and its finding 16 (reset BP with one
   shorting switch, dropping LEVEL2).
3. The size, 210 x 100 mm, and the voices' arrangement: a capped draft copied eight times, with
   eleven placement lines a voice relaxed (the State entry at the top). The layout agent's one
   note stands as geometry: the TLV9064's bypass capacitor is 7 to 10 mm from the two pins it
   bridges; both pins have their own plane vias within 1.7 mm.
4. A voice's own VREF from its parked TLV9064 section: takes the -74 dB path between voices
   away, changes the reviewed core.
5. The codec stays (the board layer boots unchanged; the voices reach USB audio and effects
   through its line inputs).

Not shown, or shown only in simulation:
- Nothing is built. Every figure is ngspice with the library's LM13700 model and behavioural
  op amps, switches and comparators written from the data sheets (`sim/models.lib`).
- Requirement 1 at the LM13700's worst-case offset: `evidence/offset33.py`. One amplifier at
  its 4 mV limit holds; both integrators at the limit together defeat the servo in two of the
  four corners, and integrator 2 at +4 mV would not simulate. Typical is 0.4 mV.
- Temperature: the top note at 50 C (the State entry above). Elsewhere the servo pulled in
  from the 27 C codes at 0 and 50 C by itself, from as much as 124 % THD at the start, so no
  coarse tuning step was needed in simulation; whether that holds over a real converter's
  spread at temperature is not shown (the tolerance units are one draw each).
- The reset switches' kick (280 mV for 50 ns at a summing node) and VRS/VREF under it with
  TI's own TLV9064 model; a DAC through 220 ohm, a multiplexer and 33 nF at the bench; the
  hold capacitors' droop between refreshes on this core (`evidence/cv_refresh.py` is the 11/13
  core's).
- The codec's line inputs at 2.9 V peak to peak from four voices: its PGA has to come down;
  not checked against the NAU88C22's input range in firmware.
- Firmware for this board: the servo (`mcu/servo.c`) is the 11/13 one, compiled and closed
  around the simulated voice; the board layer's hooks, the CV refresh DMA on port A, the
  codec's LLIN/RLIN registers and the crystal's PLL setup are not written.
