# The work, step by step

An eight-voice sound source built on a state-variable filter's two integrators. A timer resets both once a period; between resets they ring. This is the work in the order it was done, one picture a step. Nothing was built: every figure is from ngspice on the netlists in this folder, and each step names the command that reproduces it.

**The exponential converter is Chris's and has not arrived. Every result that involves the frequency control was got with a labelled stand-in.**

The full account, the file list and what could not be shown are in [README.md](README.md). The same walkthrough as a page, with the sound files playable: `walkthrough.html`. Figures: `python3 evidence/figures.py && python3 evidence/walkthrough.py`.

| | requirement | | |
| --- | --- | --- | --- |
| 1 | Synced sine, THD under 1 % with the sync counted | **met in part** | 0.14–0.21 % on all 128 notes; not met with an LM13700 at its worst-case offset (step 9) |
| 2 | The MCU resets the integrators and sets the level | met | within 0.03 mV for the sine, 4.9 mV in the hardest case |
| 3 | The MCU controls frequency and resonance | met | 8.17 Hz to 21.6 kHz; 1/Q from below zero to 0.71 |
| 4 | Eight voices from one microcontroller | met | eight timers; all eight simulated together, crosstalk −101 dB or lower |
| 5 | Zero aliasing | met | nothing between the harmonics down to the simulator's floor, −116 dB |
| 6 | Pitch within 1 cent on every MIDI note | met | worst case 0.136 cents |

## 1. The brief's example, run as given

One integrator, reset by a timer to a level a DAC sets. The ramp runs from 0.40 V to 1.535 V and the period is 2.2727 ms whatever the ramp current is: the timer holds the pitch.

![The brief's DCO: a ramp that a timer resets to 0.4 V every 2.27 ms](figures/walk_01_brief_dco.png)

    ngspice -b example/dco.cir

## 2. The same idea with two integrators

A state-variable filter's two integrators ring like a pendulum. Reset both once a period and let them turn exactly once in between, losing nothing, and the reset finds the pair where it would have put it: nothing jumps, and the output is a pure sine at the timer's pitch.

Get either thing wrong and the reset has a correction to make every period. That correction is the distortion: 3.75 % THD with the pair 5 % slow, 4.70 % with a 1/Q of 5 %.

![Idealized two-integrator DCO: tuned, 5 % slow, and losing 5 %](figures/walk_02_ideal_pair.png)

    ngspice -b ideal/rdco.cir

## 3. How wrong may the analog pair be?

Sweeping the idealized netlist gives the budget every later choice was made against: THD is 0.74 times the mistuning and 0.94 times the 1/Q left in the ring. For 1 % the pair must be within 1.36 % (23 cents) of the pitch and within 1.06 % of losing nothing.

A wrong turn worth recording: the pair stands still while the reset pulse holds it, so the obvious thing is to raise the resonant frequency until a whole turn fits in what is left. That is twenty times worse than leaving it equal to the pitch (1.5 % against 0.07 % for a pulse 2 % of the period). The turn the pair has not finished is exactly as long as the wait, so the reset's jump makes up for it.

![THD against mistuning, against loss, and against the reset pulse width](figures/walk_03_budget.png)

    python3 ideal/budget.py

## 4. The real circuit

Each integrator is half an LM13700 charging a 2.2 nF C0G capacitor, with a TLV9064 follower. A third LM13700 half sets the damping. One 74LVC1G3157 on each capacitor does the reset. The LM13700 needs 9.5 V across it, so the cell feeds a boost converter and a charge pump: about +6 V and −5.5 V.

The orange box is the exponential converter. It is Chris's and has not arrived, so every simulation below runs on a labelled stand-in: an ideal current that doubles every 0.14 V, with no temperature behaviour.

![Schematic of one voice](figures/walk_04_schematic.png)

    python3 bom.py --check    # 308 parts of 43 kinds, all in the library

## 5. The reset, close up

Requirement 2. The hardest reset there is: the top note with the pair ringing at 3.3 times the pitch, so the reset finds both capacitors nearly half a volt from home. They are within 1 mV of where they settle after about 120 ns of the 1 µs pulse.

Two residues show on the millivolt scale. While the switch is closed the integrator is still pushing current through its 7.8 Ω, which holds bp 4.9 mV off. When the switch opens, charge injection leaves about −3 mV. Both are the same every period, so they move the level and add no distortion. In the sine the first is 0.03 mV.

![Both integrator capacitors during one reset pulse](figures/walk_05_reset.png)

    python3 evidence/req2_reset.py

## 6. Nothing analog holds the pair on the pitch, so the firmware does

A free-running pair drifts, and the budget is 1.36 %. So the firmware measures each sounding voice with two of the STM32's comparators and a capture timer, and trims two DAC codes: one for how fast the pair turns, one for how much it loses.

The test runs the real servo, the C that goes on the chip compiled for the PC, around the SPICE circuit. It sees only what the capture registers would hold. Started 6 % off with 1.8 % of 1/Q, it is locked in four steps at 0.16 % THD. The second line is a unit with every part off nominal.

The first version of this measurement took the wave's size on trust and was 0.1 % out; real offsets would have made that several percent. The one that works times one waveform against thresholds a known distance apart.

![Mistuning, loss and THD at each servo step](figures/walk_06_servo.png)

![The simulated A4 sine at lock, 2 % flat, and with 2 % loss](figures/sine_lock.png)

    python3 evidence/req1_sine.py

## 7. Every note, and hot and cold

Requirement 1 on nominal parts. All 128 notes lock, between 0.14 % and 0.21 % THD with every harmonic to the 1023rd counted, so the reset's own glitch is in the number. At 0 °C and 50 °C the worst is 0.23 %.

![THD at lock for all 128 notes, and at 0 and 50 °C](figures/thd_notes.png)

    python3 evidence/req1_sine.py --all    # and --temps 0,50

## 8. Real parts' tolerances

Twelve units with every resistor, capacitor, offset, switch, comparator, rail and the converter drawn from its tolerance, three notes each. The servo starts from the nominal codes and has to find each unit's tuning. All 36 lock; the worst is 0.23 %.

![THD at lock for twelve toleranced units](figures/walk_12_units.png)

    python3 evidence/tolerance.py

## 9. Where it breaks: the LM13700's input offset

Found late, and not fixed. An input offset moves the centre a wave swings about by 57 mV for every millivolt, and the waves have only 0.2 V of room under them. The datasheet allows ±4 mV.

With lp reset to the top of its swing, as first designed, +2 mV on integrator 1 already puts the wave on the rail. Turning the wave over, so lp is put on the bottom and its free end is where the room is, fixes integrator 1. Integrator 2 at −4 mV still puts bp on the rail at the full 0.8 V level: 1.55 % THD.

At a 0.65 V level either integrator can be at the limit (0.24 % at worst). With both at the limit together three of the four corners fail even there. So requirement 1 holds to ±2 mV at full level, five times the typical offset, and not at the datasheet worst case.

![Where lp and bp swing against the rail for each offset and reset level](figures/walk_10_offsets.png)

    python3 evidence/tolerance.py

## 10. Frequency and resonance under the microcontroller

Requirement 3. The frequency DAC covers 8.17 Hz to 21.6 kHz at 280 codes an octave, so one code is 4.3 cents: that is the step the servo trims to. The resonance DAC takes 1/Q from 0.71 down through zero and slightly beyond, where the ring grows. Set the pair above the pitch and the same voice makes the resonant waves.

![Resonant frequency and 1/Q against DAC code](figures/walk_07_controls.png)

![A2 with the pair ringing at 3 and 7.3 times the pitch](figures/resonant.png)

    python3 evidence/req3_control.py

## 11. Eight voices together

Requirement 4. Eight timers, one per voice, on one STM32G474, using 32 of its 52 pins. All eight voices run in one simulation with the references, supplies and mixer they share. Each sine is within 0.02 % of what the voice makes alone, and the other seven sit at −101 dB or lower in any one voice's output.

![Mixer output of eight voices, and each voice's THD alone and together](figures/walk_08_eight_voices.png)

    python3 evidence/req4_voices.py

## 12. Zero aliasing

Requirement 5. The sound is never sampled, and every period is a whole number of timer ticks, so the wave repeats exactly and has harmonics and nothing else. A search between the harmonics finds nothing down to the simulator's own floor. The same search on a control, with the resets timed the way a sampled oscillator times them, finds its aliases at −37 dB and −23 dB. Below the floor the claim rests on the argument.

![Largest line between harmonics: the design and a phase-accumulator control](figures/alias.png)

    python3 evidence/req5_alias.py

## 13. Pitch

Requirement 6. The largest rounding error of the whole-number periods is 0.058 cents, at the top note. With the crystal's tolerance, temperature and aging the worst case is 0.136 cents. The simulated output's period equals the timer's to 0.00004 cents, whether the analog pair is tuned or 1 % off.

![Pitch rounding error for all 128 MIDI notes](figures/walk_09_pitch.png)

    python3 evidence/req6_pitch.py

## 14. The lowest notes and switch leakage

An open question for a bench. At the bottom of the keyboard the integrators run on about 90 nA, so a leak out of an integrator capacitor matters. Every note holds with 10 nA. At the reset switch's datasheet limit, 200 nA, notes 0 to 36 fail. The sheet gives only that test limit; real CMOS switches at room temperature leak picoamps.

![THD at lock against reset-switch leakage for the five lowest octave notes](figures/walk_11_leakage.png)

    python3 evidence/leakage.py

## 15. Listen

lp out of the transistor-level simulation, recorded the way a sound card would: 20 kHz low-pass, 48 kHz, 24 bit.

- [`audio/1_sine_A4.wav`](audio/1_sine_A4.wav): One voice, A4, the plain sine
- [`audio/2_notes_and_levels.wav`](audio/2_notes_and_levels.wav): Ten notes over five octaves, each shaped with the reset level alone: there is no VCA
- [`audio/3_resonant_sweep.wav`](audio/3_resonant_sweep.wav): A2 with the pair ringing from the pitch up to 24 times it and back
- [`audio/4_resonance_amount.wav`](audio/4_resonance_amount.wav): A2 ringing at 7.3 times the pitch while 1/Q goes from 0.5 to 0.01 and back
- [`audio/5_eight_voices.wav`](audio/5_eight_voices.wav): Eight voices coming in one at a time
- [`audio/6a_glide_timer.wav`](audio/6a_glide_timer.wav): A bright resonant wave gliding from 1 kHz to 6.6 kHz, resets from the voice timer
- [`audio/6b_glide_aliased_control.wav`](audio/6b_glide_aliased_control.wav): A control, not the design: the same glide with resets from a 48 kHz phase accumulator. The tones that move against the glide are aliases

    python3 audio/render.py

## Not shown

- The exponential converter: everything ran on the stand-in, which has no temperature drift.
- Anything on a bench. Nothing was built.
- Noise. Not simulated; the servo was tested with noiseless comparators.
- Requirement 1 at the LM13700's worst-case offset (step 9).
- The boost converter: datasheet arithmetic only, the library has no model of it.
- The firmware on a chip: it compiles without warnings and has never run.
- Aliasing below the simulator's floor: there the claim rests on the argument, not the measurement.

The complete list is in the README.

## Every check, as the reports print it

```
cv_refresh.txt             PASS  refresh line beside the note, 25 C worst-case leakage: -104 dBc (typical -111 dBc)
leakage.txt                PASS  every note down to note 0 holds with 1 nA of switch leakage
models_check.txt           PASS  TLV9064 unity-gain crossing 8.6 MHz (sheet: GBP 10 MHz)
models_check.txt           PASS  TLV9064 phase margin 59 deg (sheet: 55 deg)
models_check.txt           PASS  TLV9064 slew rate 6.4 V/us (sheet: 6.5 V/us)
models_check.txt           PASS  TLV9064 2 V step to 0.1 % in 0.33 us (sheet: 0.5 us)
models_check.txt           PASS  74LVC1G3157 on resistance 7.8 ohm (sheet: 7.8 ohm typ at 3.3 V)
models_check.txt           PASS  74LVC1G3157 charge injection -5.1 pC into 0.1 nF (sheet: 5.0 pC, sign not given)
models_check.txt           PASS  74LVC1G3157 enable time 3.6 ns (sheet: 4.0 typ, 1.8 to 7.6)
models_check.txt           PASS  74LVC1G3157 disable time 4.2 ns (sheet: 3.6 typ, 1.7 to 5.3)
models_check.txt           PASS  STM32G474 comparator delay 16.8 ns (sheet: 16.7 typ, 31 max)
models_check.txt           PASS  TMUX1308 charge injection -0.76 pC into 100 pF (sheet: -1 pC)
models_check.txt           PASS  TMUX1308 on resistance 120 ohm (sheet: 120 ohm typ at 3.3 V)
power.txt                  PASS  LM13700 always has its 9.5 V minimum; the 3.3 V analog regulator always has headroom
power.txt                  PASS  peak switch current 295 mA is 59 % of the AP3012's typical limit, on a 920 mA-saturation inductor
power.txt                  PASS  at 3.0 V the MCU still has 2.75 V: above the 2.4 V its 2.048 V reference needs, and its 2.0 V logic-high threshold into the 3.3 V switches is met
power.txt                  PASS  worst THD across the rail corners 0.193 %
power.txt                  PASS  with ripple, nothing between the harmonics below 20 kHz above -107 dB
req1_sine.txt              PASS  the servo locked on all 13 cases
req1_sine.txt              PASS  worst THD at lock 0.184 % (note 48, 27 C, -0.80 V): under 1 %
req1_sine_065.txt          PASS  the servo locked on all 13 cases
req1_sine_065.txt          PASS  worst THD at lock 0.166 % (note 36, 27 C, -0.65 V): under 1 %
req1_sine_all.txt          PASS  the servo locked on all 128 cases
req1_sine_all.txt          PASS  worst THD at lock 0.212 % (note 89, 27 C, -0.80 V): under 1 %
req1_sine_temperature.txt  PASS  the servo locked on all 26 cases
req1_sine_temperature.txt  PASS  worst THD at lock 0.231 % (note 96, 0 C, -0.80 V): under 1 %
req2_reset.txt             PASS  sine: capacitors within 0.03 mV of the level asked for at the end of the pulse
req2_reset.txt             PASS  hard case: within 4.9 mV (0.6 % of a 0.8 V level)
req2_reset.txt             PASS  the slowest reset was within 1 mV of where it ended after 12 % of the pulse
req3_control.txt           PASS  range 8.17 Hz to 21592 Hz covers note 0 (8.18 Hz) to note 127 (12544 Hz)
req3_control.txt           PASS  frequency rises with code throughout
req3_control.txt           PASS  1/Q from -0.004 (the ring grows) to 0.71, through zero
req4_voices.txt            PASS  pin map agrees with the datasheet: eight reset outputs on eight timers
req4_voices.txt            PASS  firmware compiles for the STM32G474 against ST's header, no warnings
req4_voices.txt            PASS  the servo locked each of the eight notes on a voice alone
req4_voices.txt            PASS  worst voice among the eight: 0.220 % THD
req4_voices.txt            PASS  other voices in a voice's output: -101 dB at worst
req5_alias.txt             PASS  with the timer, nothing between the harmonics above -116 dB: the simulator's floor
req5_alias.txt             PASS  the control's aliases stand 79 dB and 93 dB above that floor, so the search does see aliasing
req6_pitch.txt             PASS  every note within 1 cent: worst case 0.1359 cents
req6_pitch.txt             PASS  every period is a whole number of timer ticks (no fractional divider anywhere)
req6_pitch.txt             PASS  the output period is the timer period to within 0.00004 cents, mistuned or not
req6_pitch.txt             PASS  simulated pitch plus crystal tolerance within 1 cent: 0.1359 cents worst
tolerance.txt              PASS  the servo locked in 36 of 36 cases
tolerance.txt              PASS  worst THD 0.232 % (unit 1, note 69)
tolerance.txt              PASS  level -0.8 V: holds to +-2 mV on either integrator (worst THD 0.216 %); typical is 0.4 mV
tolerance.txt              PASS  level -0.65 V: holds across the whole +-4 mV on either integrator (worst THD 0.240 %)
tolerance.txt              NOT MET at level -0.8 V and the 4 mV limit: worst THD 1.55 % (integrator 2 at -4 mV: bp runs into the lower rail)
tolerance.txt              NOT MET with both integrators at the 4 mV limit together, at -0.65 V: 3 of the 4 corners fail
tolerance.txt              NOT MET at level +0.8 V beyond +-1 mV: worst THD 12.47 % (lp runs into the lower rail). Do not use the level above the centre.
```
