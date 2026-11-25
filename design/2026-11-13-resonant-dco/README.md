# An eight-voice resonant DCO

A DCO built on a state-variable filter's two integrators. A timer resets both
integrators once a period, to levels the microcontroller sets; between resets
the pair rings at a frequency and a resonance the microcontroller also sets.
With the ring set to turn exactly once a period and to lose nothing, the
reset finds the pair where it would have put it, and the output is a sine at
the timer's pitch.

Nothing was built. Everything below is ngspice 42 on the netlists in this
folder.

**[WALKTHROUGH.md](WALKTHROUGH.md) shows the work step by step, with a figure
for each step** (`walkthrough.html` is the same with the sound files playable).

**One thing is missing: the exponential converter.** It is Chris's, I asked
for it at the start, and it had not arrived when this was written. The design
is built around a socket for it (`sim/expo.inc`) holding a labelled stand-in
(`sim/expo_standin.inc`: an ideal current that doubles every 0.14 V, with no
temperature behaviour). Every number below that involves the frequency
control voltage was got with the stand-in. See "What I could not show".

| | requirement | what the simulation shows |
| --- | --- | --- |
| 1 | synced sine, THD under 1 % with the sync counted | THD at lock, every harmonic counted: 0.14 % to 0.18 % on 13 notes across the keyboard (0.09 % to 0.17 % at the 0.65 V level); all 128 notes: 0.14 % to 0.21 %, every one locked; 0 °C and 50 °C: worst 0.23 %. 12 units with every part at a random point in its tolerance, three notes each: 36 of 36 locked, worst 0.23 %. **Not met with an LM13700 at its datasheet offset limit and full level**: see "Which way up". |
| 2 | the MCU resets the integrators and sets the level | capacitors within 0.03 mV of the DAC's level at the end of the pulse (sine); within 4.9 mV in the hardest case (pair ringing at 3.3 times the top note); settled 120 ns into a 1 µs pulse. Opening the switch then leaves −3 mV of charge injection, the same every period |
| 3 | the MCU controls frequency and resonance | 8.17 Hz to 21.6 kHz, 280 DAC codes an octave; 1/Q from −0.004 (the ring grows) through zero to 0.71 |
| 4 | eight voices, one microcontroller | eight voice timers, pin map checked against the datasheet, firmware compiles; all eight simulated together on eight notes: worst voice 0.22 % THD, the other seven at −101 dB or lower in any one voice's output |
| 5 | zero aliasing | nothing between the harmonics down to the simulator's floor: −135 dB for the top note's sine, −116 dB for a resonant wave. The same search finds a phase-accumulator control's aliases at −37 dB and −23 dB |
| 6 | pitch within 1 cent, every MIDI note | worst case 0.136 cents (0.058 rounding at note 127 + 0.078 crystal and aging); the simulated output's period equals the timer's to 0.00004 cents, with the pair tuned or 1 % off |
| | one LiPo cell, 3.0 V to 4.2 V | boost converter at 59 % of its switch-current limit at 3.0 V (arithmetic, not simulated); the voice holds 0.19 % THD or better at every corner of the rails |

## The idea

`example/dco.cir` is the brief's DCO: one integrator, reset by a timer to a
level. `ideal/rdco.cir` is the same thing with a second integrator, idealized
the same way:

| what the MCU programs | in the netlist | what it does to the sound |
| --- | --- | --- |
| when the pair is reset (a timer) | `fevent` | the pitch, exactly |
| what lp is reset to (a DAC) | `level` | the size of the wave |
| what bp is reset to (a DAC) | `level2` | the phase it starts at |
| how fast the pair turns (a DAC) | `fres` | the resonant frequency |
| how fast it dies away (a DAC) | `damp` | the resonance, 1/Q |

Run it with `ngspice -b ideal/rdco.cir`: ±1 V sine, period 2.2727 ms.

`ideal/budget.py` sweeps that netlist to find how wrong the analog pair may
be before the reset shows as distortion. This set every tolerance in the real
circuit:

- THD = 0.74 × detune. The pair may be 1.36 % (23 cents) off the pitch before
  the reset alone makes 1 %.
- THD = 0.94 × (1/Q left in the ring). 1.06 % of 1/Q makes 1 %.
- The reset pulse costs almost nothing if the resonant frequency is set equal
  to the pitch (0.07 % THD for a pulse 2 % of the period). Raising the
  resonant frequency so a whole turn fits in what the pulse leaves is the
  obvious thing to do and is twenty times worse. The pair stands still while
  it is held; the turn it had not finished when the next reset comes is
  exactly that long; so the reset's jump makes up for the wait.

## The circuit

![one voice](figures/voice.svg)

| file | what it is |
| --- | --- |
| `sim/voice.inc` | the core: two LM13700 integrators, the resonance amplifier, the two reset switches |
| `sim/channel.inc` | a whole voice: the core, its three hold amplifiers, the resonance current source, the converter socket |
| `sim/system.cir` | eight voices and what they share: references, bp level, supplies, mixer |
| `sim/bench.cir` | one voice as the MCU sees it: three DAC voltages and a reset in, two comparator outputs back |
| `sim/core.cir` | the core with its bias currents set directly, for characterising it |
| `sim/hold.cir` | one held control voltage being refreshed |
| `sim/play.cir` | one voice played, for the sound files |
| `sim/expo.inc` | **the exponential converter's socket. Holds the stand-in.** |
| `sim/models.lib` | behavioural models of the TLV9064, 74LVC1G3157, TMUX1308 and the STM32's comparator, written from the library's datasheets |
| `bom.py` | every part, checked against the library: 308 parts of 43 kinds |

The LM13700 is the library's transistor-level model
(`parts/LM13700MX_NOPB/spice/model.lib`), included from where it lives.

**The integrators.** Each is half an LM13700 charging a 2.2 nF C0G capacitor,
followed by a TLV9064 follower. The signal reaches the LM13700's inputs
through 22k/390 Ω (1/57), so a 0.8 V wave drives it with 14 mV: enough to keep
its tanh down to 0.15 % THD, which is the floor of this design. Frequency is
23.2 MHz per amp of bias current: 0.35 µA at note 0, 0.55 mA at note 127,
0.93 mA at 21.6 kHz. (The library has no 1 nF C0G; 2.2 nF is the nearest.)

**The loss, and R4.** With the resonance amplifier off, the integrators' own
output resistance leaves 1/Q = +0.30 % at low notes, falling to zero at the
top as phase lag takes over. That alone would be 0.3 % THD. R4 (3 MΩ) feeds a
little of bp back in phase, worth −0.75 %, so that "no loss" always lies
inside the resonance DAC's range and the servo can find it.

**The resonance.** A third LM13700 half turns bp into a current in R2, which
is damping. 1/Q is proportional to its bias current, which Q1 and a hold
amplifier make as (1.80 V − CVQ)/12k: 0.03 % of 1/Q per DAC code, from
slightly negative (the ring grows) to 0.71.

**The resets.** One 74LVC1G3157 on each integrator capacitor, closed by the
voice timer's pulse for 1 µs. 7.8 Ω into 2.2 nF: the capacitor is within 1 mV
in 120 ns. lp goes to LEVEL, a per-voice held DAC voltage behind 47 Ω and
1 µF; bp goes to LEVEL2, one buffered DAC output for all voices. With no
loss in the ring, LEVEL is the size of the wave: there is no VCA, and an
envelope is the level DAC moving (`audio/2_notes_and_levels.wav`).

**Levels.** Everything is a fraction of VREF+ = 2.048 V, the STM32's own
reference buffer. The wave swings about VREF+/2 = 1.024 V, up to ±0.8 V.

**Which way up, and the LM13700's offset.** lp is reset to a level *below* the
centre: it is put on the bottom of its swing, at 0.224 V, and swings up from
there. The other way up is the same wave inverted, and on nominal parts it
measures the same; on real ones it does not. An input offset in an LM13700
moves the centre its integrator's output swings about by 57 mV for every mV
(the same 1/57 that keeps the tanh quiet), and the waves have 0.2 V of room
under them and 1.4 V over.

- lp is pinned to its reset level at one end, so the other end moves by twice
  the shift. Pinned at the top, +2 mV of offset on integrator 1 puts the
  bottom on the rail (0.54 % THD, and 12 % at +4 mV). Pinned at the bottom, the free end is the
  top, where the room is, and integrator 1 can have the whole ±4 mV.
- bp swings about its own shifted centre. −4 mV on integrator 2 moves it 0.2 V
  down, and at full level bp then touches the lower rail: 1.55 % THD.

So, with lp reset to the bottom (`evidence/tolerance.py`, at A4):

| LM13700 input offset | level 0.8 V | level 0.65 V |
| --- | --- | --- |
| typical, 0.4 mV | holds | holds |
| ±2 mV, either integrator | holds (0.22 % THD at worst) | holds |
| ±4 mV, the datasheet limit, one integrator | **does not hold: up to 1.55 % THD** | holds (0.24 % at worst) |
| ±4 mV on both integrators at once | not run: one alone already fails | **does not hold: 3 of the 4 corners fail** |

Requirement 1 is met at 0.8 V for offsets to ±2 mV, five times typical. With
one integrator at the datasheet limit it is met only if the level is kept to
0.65 V, 1.8 dB less. That is one constant in the firmware (`LEVEL_LIMIT` in
`mcu/rdco_g474.c`); I left it at 0.8 V because the rest of the evidence was
run there, and `req1_sine_065.txt` shows the keyboard at 0.65 V. With both
integrators at the limit together it is not met even at 0.65 V: in one
corner bp is on the lower rail, and in two the wave is small and so far off
centre that the servo, which sets its thresholds from the level asked for,
does not lock.

The cure for the rail is to raise the centre to about 1.3 V, so there is room
on both sides, and run the followers from 5 V so the top of the wave stays out
of their input crossover. The cure for the servo is to have it find where bp
really swings before it sets its thresholds; it has the comparators for that.
I found this late and have made neither change.

**Control voltages.** Three DAC pins, each through a TMUX1308 onto eight
33 nF C0G hold capacitors (frequency, resonance, level for each voice). The
refresh is run by a timer and DMA with no code in the loop: 5 µs a voice,
25 kHz a frame.

**Supplies.** The LM13700's datasheet minimum is 9.5 V across it (see "Found
on the way"), so one cell cannot run it directly:

- cell → AP3012 boost (1.5 MHz) → 6.6 V → 4.7 Ω / 47 µF → V+ ≈ +6.05 V
- the boost's switch node → two BAT54WS and a capacitor → 4.7 Ω / 47 µF →
  V− ≈ −5.5 V. A charge pump at the boost's own 1.5 MHz, not an ICL7660 at
  10 kHz in the middle of the audio band.
- 6.6 V → LDL1117S33R → 3.3 V for the op amps, switches and multiplexers
- cell → LP5907-3.3 → the microcontroller (2.75 V to 3.3 V as the cell runs
  down; nothing analog depends on it, because every level comes from VREF+)

## The microcontroller's side

| file | what it is |
| --- | --- |
| `mcu/notes.py` → `mcu/note_table.h` | the divisors for all 128 notes |
| `mcu/pins.py` → `mcu/pinmap.h` | the pin map, checked against the datasheet |
| `mcu/servo.c`, `servo.h` | the tuning servo: plain C, no hardware in it |
| `mcu/rdco_g474.c` | the STM32G474 layer: clocks, timers, DACs, DMA refresh, comparators, capture |
| `mcu/build.sh` | compile check against ST's device header |

**Pitch.** Eight timers (TIM1, 3, 4, 5, 8, 15, 16, 17), one per voice, each
making its voice's reset pulse on channel 1. The period is
(PSC+1)·(ARR+1) ticks of 170 MHz, whole numbers, chosen per note by
`notes.py`. PSC, ARR and the pulse width are all buffered registers and
change together at an overflow, so a note change never cuts a period short.

**Tuning.** Nothing analog holds the pair on the pitch, so the firmware
measures each sounding voice and trims two DAC codes. One voice at a time is
switched (three more TMUX1308) to two of the chip's comparators. TIM2, a
32-bit timer restarted by that voice's reset pulse, captures when lp and bp
cross thresholds set by DAC3:

- bp's threshold is stepped through four values, two a little over its reset
  level and two a little under. bp leaves its reset level going down and
  comes back down to it as the turn closes; timing it against thresholds a
  known distance either side gives the time of a whole turn. Nothing about
  the wave's size, its centre, the switch's charge injection or the
  comparator's offset or delay enters: it is one comparator timing one
  waveform against thresholds a known distance apart.
- lp's threshold sits just under its reset level. If the ring loses, lp
  climbs back later than it left; that asymmetry is the damping.

`servo.c` turns eight timestamps into two corrections. It learns each DAC's
slope from its own last move, so a converter whose volts per octave are not
what was assumed still converges. It starts on wide thresholds, which catch a
pair up to 5 % slow, and moves to close ones for the final trim; lock is only
ever declared on the close ones. The first version of this measurement took
the wave's size on trust and was 0.1 % out; the LM13700's real offsets would
have made that several percent. `tools/bench.py` runs this C, compiled for
the PC, against the SPICE circuit, giving it only what the capture registers
would hold in whole 170 MHz ticks.

**Pins.** 32 of the LQFP64's 52 I/O. `python3 mcu/pins.py` prints the map.
Routing inside the chip that the datasheet does not tabulate (DAC3 to the
comparators, comparators to TIM2's inputs, DAC4 to op amp 4) was read from
ST's HAL headers, which are not in the library; `pins.py` lists each line
and where it came from.

## Evidence

Every line can be rerun. `sh run_all.sh` does all of it (an hour and three
quarters on four cores) and leaves the reports in `evidence/results/`. The
reports there are from the code as it stands.

| what | run | report |
| --- | --- | --- |
| the brief's DCO, as given | `ngspice -b example/dco.cir` | 0.40 V to 1.535 V, period 2.2727 ms |
| the idealized resonant DCO | `ngspice -b ideal/rdco.cir` | ±1 V sine, period 2.2727 ms |
| how wrong the pair may be | `python3 ideal/budget.py` | THD = 0.74 × detune, 0.94 × 1/Q |
| the models match their datasheets | `python3 evidence/models_check.py` | `models_check.txt`: 11 checks |
| **1** sine under 1 % | `python3 evidence/req1_sine.py` (`--all`, `--temps 0,50`, `--levels -0.65`) | `req1_sine.txt`, `req1_sine_all.txt`, `req1_sine_temperature.txt`, `req1_sine_065.txt` |
| **1** with real parts' tolerances | `python3 evidence/tolerance.py` | `tolerance.txt` |
| **2** reset and level | `python3 evidence/req2_reset.py` | `req2_reset.txt` |
| **3** frequency and resonance | `python3 evidence/req3_control.py` | `req3_control.txt` |
| **4** eight voices | `python3 evidence/req4_voices.py`, `python3 mcu/pins.py --check`, `sh mcu/build.sh` | `req4_voices.txt` |
| **5** zero aliasing | `python3 evidence/req5_alias.py` | `req5_alias.txt` |
| **6** pitch | `python3 evidence/req6_pitch.py`, `python3 mcu/notes.py --check` | `req6_pitch.txt` |
| the cell, 3.0 V to 4.2 V | `python3 evidence/power.py` | `power.txt` |
| control-voltage refresh | `python3 evidence/cv_refresh.py` | `cv_refresh.txt` |
| switch leakage, low notes | `python3 evidence/leakage.py` | `leakage.txt` |
| every part is in the library | `python3 bom.py --check` | 308 parts, 43 kinds |

How requirement 1 is tested, since everything rests on it: each note starts
with its frequency code 6 % off and its resonance code far enough off to leave
1.8 % of 1/Q. The servo (the C that goes on the STM32, compiled for the PC) is
closed around the SPICE circuit and sees only capture-register values. When
it reports lock, distortion is measured from the analog waveform over whole
periods of the timer, every harmonic from the 2nd to the 1023rd, no bandwidth
limit, so the reset's own glitch is counted.

![THD at lock](figures/thd_notes.png)

![the sine and what the servo is for](figures/sine_lock.png)

Zero aliasing rests on an argument, and the measurement checks it: the sound
is never sampled, and every period is a whole number of timer ticks, so the
wave repeats exactly and has harmonics and nothing else. `req5_alias.py`
searches between the harmonics over 32 periods, then does the same with the
resets timed by a phase accumulator on a 1 MHz clock, the way a sampled
oscillator times them. That control's aliases stand 79 dB and 93 dB above the
floor of the search.

![aliasing search](figures/alias.png)

![resonant waves](figures/resonant.png)

## Listen

`audio/`, made by `audio/render.py`. Every file is lp out of the
transistor-level simulation, recorded the way a sound card would: 20 kHz
low-pass, 48 kHz, 24 bit. The low-pass is the recording's, not the
instrument's.

| file | what it is |
| --- | --- |
| `1_sine_A4.wav` | one voice, A4, the plain sine |
| `2_notes_and_levels.wav` | one voice, ten notes over five octaves, each shaped with the reset level alone: there is no VCA |
| `3_resonant_sweep.wav` | A2 with the pair ringing from the pitch up to 24 times it and back, 1/Q 0.06 |
| `4_resonance_amount.wav` | A2 ringing at 7.3 times the pitch while 1/Q goes from 0.5 to 0.01 and back |
| `5_eight_voices.wav` | eight voices coming in one at a time. Eight single-voice simulations summed; the eight-voice netlist was run for 55 ms and has the other seven at −101 dB or lower in each voice's output |
| `6a_glide_timer.wav` | a bright resonant wave gliding from 1 kHz to 6.6 kHz, resets from the voice timer |
| `6b_glide_aliased_control.wav` | **a control, not the design**: the same glide with the resets timed by a 48 kHz phase accumulator. The tones that move against the glide are aliases |

## What I could not show

- **The exponential converter.** Not here. With the stand-in: the frequency
  range, the codes per octave, the servo's starting guesses, and above all
  temperature (the stand-in has none; a real converter drifts, and following
  that drift is what the servo is for). Also unchecked: that the converter
  can drive the LM13700's bias pins, which sit about 1.2 V above V−
  (−4.3 V), and what supplies it wants.
- **Anything on a bench.** No part was touched. All of it is simulation.
- **Noise.** Not simulated at all: no signal-to-noise figure, and the servo
  was tested with noiseless comparators. A real comparator chatters at a slow
  crossing; the firmware would have to filter that.
- **The LM13700 as built.** The library's model has perfectly matched
  transistors and (its own note says) no gm roll-off beyond the transistors'
  capacitances. I put input offset back by hand (`evidence/tolerance.py`).
  The loss that R4 cancels comes from that model's Early voltages; a real
  part will differ, which is why it is trimmed by the servo and not by a
  fixed resistor alone.
- **The other parts' real behaviour.** The op amp, switch, multiplexer and
  comparator are my models from datasheet numbers
  (`evidence/models_check.py` holds them to those numbers), not the makers'.
  They leave out noise, supply rejection, and the TLV9064's input-stage
  crossover 1.4 V under its supply (1.9 V on 3.3 V). The wave tops out at
  1.82 V on a nominal part, but a part at the offset limit swings to 2.29 V,
  through that crossover.
- **Requirement 1 at the LM13700's worst-case offset.** Not met at full
  level with one integrator at the ±4 mV limit, and not met at 0.65 V with
  both there together (three corners of four): see "Which way up" above. Shown to hold to
  ±2 mV at 0.8 V, and to ±4 mV on one integrator at 0.65 V.
- **The same loudness from every voice.** The offset that moves lp's centre
  also changes the wave's size, by up to ±29 % at the LM13700's limit. The
  servo's bp timing already measures the real size, so the firmware could
  correct the level per voice; it does not yet.
- **Switch leakage at the lowest notes.** At the bottom of the keyboard the integrators run on about 90 nA of signal, and a leak out of an integrator capacitor pushes the wave off centre and, past a point, into the rails. `evidence/leakage.py`: every note holds with 10 nA; with 100 nA notes 0 to 24 fail; at the 74LVC1G3157 sheet's limit of 0.2 µA notes 0 to 36 fail and note 48 (131 Hz) holds. The sheet gives that leakage only as a test limit (0.1 µA "typical"); real CMOS switches at room temperature leak picoamps. Which it is needs a bench. If it is not picoamps, the TMUX1308 is specified tighter (25 nA max at 25 °C) and would do as the reset switch with a 2 µs pulse.
- **The boost converter.** No model of the AP3012 in the library, so the
  supply is datasheet arithmetic (`evidence/power.py`), with its ripple put
  on the rails by hand. Its start-up, its behaviour at light load and the
  charge pump's regulation are not shown.
- **The firmware on a chip.** `rdco_g474.c` compiles against ST's header
  with no warnings and has never run. The divisor table and the servo are
  tested; the register writes are checked only as far as names and ST's
  comments go. Not written at all: MIDI parsing, voice allocation, the
  power-up pass that fills the calibration table.
- **Zero.** Aliasing cannot be measured down to zero. The search finds
  nothing down to the simulator's own floor (−135 dB for the sine, −116 dB for a resonant wave) and
  finds a deliberate control's aliases easily; below that floor the claim
  rests on the argument (nothing is sampled, every period is a whole number
  of ticks), not on the measurement.
- **The control-voltage refresh inside a voice.** `evidence/cv_refresh.py`
  simulates one hold capacitor being refreshed and works out the lines that
  ripple would put beside a note (−111 dBc typical, −104 dBc at the multiplexer's 25 °C maximum leakage, at 25 kHz either side of the note; for the top octave one of those lands in the audio band). That is below
  what the full simulation can resolve, so it is calculated, not shown.
- **Eight voices for longer than 50 ms**, or on a board: the shared supply
  and reference impedances are as modelled, layout is not.
- **The resonant settings' accuracy.** With the pair off the pitch there is
  no servo; frequency and resonance come from what was learned on the sine.
  `req3_control.py` shows the ranges, not how well a commanded ratio is hit.
- **Crystal aging.** The ±15 ppm allowance is mine; the part's record gives
  ±10 ppm and ±20 ppm over temperature only.

## Found on the way

- `parts/LM13700MX_NOPB/spice/pins.md` says "the datasheet rates the part
  from ±2 V". The datasheet in the same folder (SNOSBW2F §6.2) recommends
  9.5 V to 32 V single, or ±4.75 V to ±16 V. I designed to the datasheet,
  which is why there is a boost converter and a negative rail.
- `STM32G474RET6` has no `pins.md` (the RBT3 does). The LQFP64 pin and
  alternate-function tables, extracted from its datasheet, are in
  `mcu/stm32g474_lqfp64.json`.
- The 74LVC1G3157's sheet gives off-state leakage only as a test limit
  (±0.1 µA "typical"). This design's lowest notes need to know the real
  figure.
- ngspice, three traps. Each would have given wrong answers quietly, or none.
  All are handled in `tools/rdco.py`, every run is checked, and every report
  ends with a count of how often each happened:
  1. It can step clean over a 1 µs reset pulse, with a PULSE source or a PWL
     one. A missed reset looks exactly like a circuit fault (it cost me a
     "failed to lock" before I saw it). Every run is checked for its resets
     and repeated with a shorter longest step if one is missing.
  2. At the very short steps around a reset edge, microfarad capacitors beside picosiemens junctions use up double precision. If a step then lands a few picoseconds short of an edge the run dies with "timestep too small". gmin is raised to 1e-11 S (10 pA per volt), a stalled run is repeated with other solver settings and a slightly different time grid, and if a particular pair of DAC codes will not simulate at all the test steps the frequency code by one and says so. In the run reported here: 411 retries in all (235 of them in `tolerance.txt`), 0 repeats for a skipped reset, 3 code pairs stepped past.
  3. An ideal voltage source straight onto a capacitor (a DAC onto an op amp
     input, a supply onto a junction) fails its convergence test on rounding
     noise at short steps. The decks put the real source impedance there, and
     the behavioural models are built from currents into resistors.

## Rerun

    sh run_all.sh            everything: an hour and three quarters on four
                             cores (ngspice 42, python3 + numpy, gcc)
    sh run_all.sh quick      without the all-notes, temperature and tolerance
                             runs: under an hour, most of it the eight voices
    python3 audio/render.py  the sound files: about a quarter of an hour

Optional: `arm-none-eabi-gcc` and `sh mcu/fetch_headers.sh` for the firmware
compile check; matplotlib for the figures (`evidence/figures.py`,
`evidence/walkthrough.py`) and the walkthrough built from them.

When the converter arrives: put it in `sim/expo.inc` as `.subckt EXPO cv abc1
abc2 vp vn` (control voltage in; two bias currents out, sourced into the
LM13700's bias pins), put its law in `nominal_code()` in
`evidence/req1_sine.py`, and rerun.
