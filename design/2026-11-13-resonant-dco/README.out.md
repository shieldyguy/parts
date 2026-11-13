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

| | requirement | what the simulation shows |
| --- | --- | --- |
| 1 | synced sine, THD under 1 % with the sync counted | THD at lock, every harmonic counted: 0.15 % to 0.21 % on 13 notes across the keyboard; all 128 notes: (not run yet); 0 C and 50 C: (not run yet). tolerances: (not run yet); . |
| 2 | the MCU resets the integrators and sets the level | capacitors within 0.04 mV of the DAC's level when the switch opens (sine); within 4.8 mV in the hardest case (pair ringing at 3.3 times the top note); settled 120 ns into a 1 us pulse |
| 3 | the MCU controls frequency and resonance | 8.16 Hz to 21.6 kHz, 280 DAC codes an octave; 1/Q from -0.004 (the ring grows) through zero to 0.67 |
| 4 | eight voices, one microcontroller | eight voice timers, pin map checked against the datasheet, firmware compiles; all eight simulated together on eight notes: worst voice 1.35 % THD, the other seven -66 dB down in any one voice's output |
| 5 | zero aliasing | nothing between the harmonics down to the simulator's floor: -129 dB for the top note's sine, -108 dB for a resonant wave. The same search finds a phase-accumulator control's aliases at -37 dB and -23 dB |
| 6 | pitch within 1 cent, every MIDI note | worst case 0.136 cents (0.058 rounding at note 127 + 0.078 crystal and aging); the simulated output's period equals the timer's to 0.0001 cents, with the pair tuned or 1 % off |
| | one LiPo cell, 3.0 V to 4.2 V | boost converter at 59 % of its switch-current limit at 3.0 V (arithmetic, not simulated); the voice holds 0.21 % THD or better at every corner of the rails |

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
1 µF; bp goes to LEVEL2, one buffered DAC output for all voices.

**Levels.** Everything is a fraction of VREF+ = 2.048 V, the STM32's own
reference buffer. The wave swings about VREF+/2 = 1.024 V, up to ±0.8 V.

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
what was assumed still converges. The first version of this measurement took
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

| what | run | report |
| --- | --- | --- |
| the brief's DCO, as given | `ngspice -b example/dco.cir` | 0.40 V to 1.535 V, period 2.2727 ms |
| the idealized resonant DCO | `ngspice -b ideal/rdco.cir` | +-1 V sine, period 2.2727 ms |
| how wrong the pair may be | `python3 ideal/budget.py` | THD = 0.74 x detune, 0.94 x 1/Q |
| the models match their datasheets | `python3 evidence/models_check.py` | `models_check.txt`: 11 checks |
| **1** sine under 1 % | `python3 evidence/req1_sine.py` (`--all`, `--temps 0,50`) | `req1_sine.txt`, `req1_sine_all.txt`, `req1_sine_temperature.txt` |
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
1.9 % of 1/Q. The servo (the C that goes on the STM32, compiled for the PC) is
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
oscillator times them. That control's aliases stand 72 dB and 86 dB above the
floor of the search.

![aliasing search](figures/alias.png)

![resonant waves](figures/resonant.png)

## Listen

`audio/`, made by `audio/render.py`. Every file is lp out of the
transistor-level simulation, recorded the way a sound card would: 20 kHz
low-pass, 48 kHz, 24 bit. The low-pass is the recording's, not the
instrument's.

(not run yet)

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
  crossover 1.4 V under its supply (1.9 V here; the wave tops out at 1.82 V).
- **Switch leakage at the lowest notes.** At the bottom of the keyboard the integrators run on about 90 nA of signal, and a leak out of an integrator capacitor pushes the wave off centre and, past a point, into the rails. `evidence/leakage.py`: every note holds with 10 nA; with 100 nA notes 0 to 24 fail; at the 74LVC1G3157 sheet's limit of 0.2 uA everything below note 48 (131 Hz) fails. The sheet gives that leakage only as a test limit (0.1 uA "typical"); real CMOS switches at room temperature leak picoamps. Which it is needs a bench. If it is not picoamps, the TMUX1308 is specified tighter (25 nA max at 25 C) and would do as the reset switch with a 2 us pulse.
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
  nothing down to the simulator's own floor (-129 dB for the sine, -108 dB for a resonant wave) and
  finds a deliberate control's aliases easily; below that floor the claim
  rests on the argument (nothing is sampled, every period is a whole number
  of ticks), not on the measurement.
- **The control-voltage refresh inside a voice.** `evidence/cv_refresh.py`
  simulates one hold capacitor being refreshed and works out the lines that
  ripple would put beside a note (-111 dBc typical, -104 dBc at the multiplexer's 25 C maximum leakage, at 25 kHz either side of the note; for the top octave one of those lands in the audio band). That is below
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
  2. At the very short steps around a reset edge, microfarad capacitors beside picosiemens junctions exhaust double precision and the run dies with "timestep too small", or worse, limps on. gmin is raised to 1e-11 S (10 pA per volt), every stalled run is repeated on a slightly different time grid and counted, and each report says how many were.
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
