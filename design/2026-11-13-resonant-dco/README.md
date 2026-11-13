# An eight-voice resonant DCO

A DCO built on a state-variable filter's two integrators. A timer resets both
integrators once a period, to levels the microcontroller sets; between resets
the pair rings at a frequency and a resonance the microcontroller also sets.
With the ring set to turn exactly once a period and to lose nothing, the
reset finds the pair where it would have put it, and the output is a sine at
the timer's pitch.

Nothing was built. Everything below is ngspice 42 on the netlists in this
folder.

**One thing is missing: the exponential converter.** It is Chris's, I asked
for it at the start, and it had not arrived when this was written. The design
is built around a socket for it (`sim/expo.inc`) holding a labelled stand-in
(`sim/expo_standin.inc`: an ideal current that doubles every 0.14 V, with no
temperature behaviour). Every number below that involves the frequency
control voltage was got with the stand-in. See "What I could not show".

RESULTS_TABLE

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
  bottom on the rail (OFFSET_TOP). Pinned at the bottom, the free end is the
  top, where the room is, and integrator 1 can have the whole ±4 mV.
- bp swings about its own shifted centre. −4 mV on integrator 2 moves it 0.2 V
  down, and at full level bp then touches the lower rail: OFFSET_BP.

So, with lp reset to the bottom (`evidence/tolerance.py`):

| LM13700 input offset, either integrator | level 0.8 V | level 0.5 V |
| --- | --- | --- |
| typical, 0.4 mV | holds | holds |
| ±2 mV | holds (OFFSET_2) | holds |
| ±4 mV, the datasheet limit | **does not hold: OFFSET_4** | holds (OFFSET_45) |

Requirement 1 is met at full level for offsets to ±2 mV, five times typical,
and at the datasheet limit only with the level kept to 0.5 V. The cure for
the last cell is to raise the centre to about 1.3 V, so there is room on both
sides, and run the followers from 5 V so the top of the wave stays out of
their input crossover. I found this late and have not made that change.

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

Every line can be rerun. `sh run_all.sh` does all of it (about 40 minutes on
four cores) and leaves the reports in `evidence/results/`.

EVIDENCE_TABLE

## Listen

`audio/`, made by `audio/render.py`. Every file is lp out of the
transistor-level simulation, recorded the way a sound card would: 20 kHz
low-pass, 48 kHz, 24 bit. The low-pass is the recording's, not the
instrument's.

AUDIO_TABLE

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
- **Requirement 1 at the LM13700's worst-case offset and full level.** It is
  not met there: see "Which way up" above. Shown to hold to ±2 mV at 0.8 V,
  and to ±4 mV at 0.5 V.
- **The same loudness from every voice.** The offset that moves lp's centre
  also changes the wave's size, by up to ±29 % at the LM13700's limit. The
  servo's bp timing already measures the real size, so the firmware could
  correct the level per voice; it does not yet.
- **Switch leakage at the lowest notes.** LEAKAGE_LINE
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
  nothing down to the simulator's own floor (ALIAS_FLOOR) and
  finds a deliberate control's aliases easily; below that floor the claim
  rests on the argument (nothing is sampled, every period is a whole number
  of ticks), not on the measurement.
- **The control-voltage refresh inside a voice.** `evidence/cv_refresh.py`
  simulates one hold capacitor being refreshed and works out the lines that
  ripple would put beside a note (REFRESH_LINE). That is below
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
- ngspice, three traps that would each have given wrong answers quietly or
  none at all. All are handled in `tools/rdco.py` and every run is checked:
  1. It can step clean over a 1 µs reset pulse. A missed reset looks like a
     circuit fault. Every run is checked for its resets and repeated if one
     is missing.
  2. SOLVER_LINE
  3. An ideal voltage source straight onto a capacitor (a DAC onto an op amp
     input, a supply onto a junction) fails its convergence test on rounding
     noise at short steps. The decks put the real source impedance there.

## Rerun

    sh run_all.sh            everything (ngspice, python3 + numpy, gcc)
    sh run_all.sh quick      without the temperature and tolerance runs
    python3 audio/render.py  the sound files (about half an hour)

Optional: `arm-none-eabi-gcc` and `sh mcu/fetch_headers.sh` for the firmware
compile check; matplotlib for `evidence/figures.py`.

When the converter arrives: put it in `sim/expo.inc` as `.subckt EXPO cv abc1
abc2 vp vn` (control voltage in; two bias currents out, sourced into the
LM13700's bias pins), put its law in `nominal_code()` in
`evidence/req1_sine.py`, and rerun.
