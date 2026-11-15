# Voice back end: state-variable filter and VCA on one LiPo cell

The analog back end of a single synthesizer voice. A 3.0–4.2 V cell goes in; audio goes
through a 20 Hz–20 kHz state-variable filter (LP and BP out, self-oscillating) and a VCA
with a DIRT control. There is no boost converter and no regulator: the LM13700s and op
amps run straight from the cell, and everything that sets a frequency or a level hangs
from a 2.5 V reference.

**Status: designed and simulated, not built; schematic drawn by the placer and signed.** The design
is the circuit file `docs/voice-backend.txt`: thirteen blocks, each drawn by `sch` with no
coordinate moves (tiles in `doc/`). The netlist agrees with the sheet on 51 nets, KiCad's ERC has
5 findings of kinds the library's signed blocks also carry, and all thirteen tiles pass the
placer's rule check. The drafter has signed all thirteen tiles and the sheet is promoted to `kicad/`. The circuit
review and the board are next. `NOTES.md` is the working
account: what changed, what is open, how to set up a container.

Every number below is from SPICE runs of that circuit file (`sim/results.md`, regenerated
11/14 on the circuit as it stands). Nothing has been measured on hardware.

## What it is built from

| Block | From | What it is |
|---|---|---|
| POWERIN | `powerin-lipo-pfet` (new, unsigned) | cell connector J1, reverse-polarity P-FET Q1, 10 uF bulk; VCC is the cell |
| REF2V5 | `vref-cj431-2v5` (new, unsigned) | CJ431 shunt U1 fed through 470 ohm: REF, 2.5 V |
| VREF | `vref-tlv9002-3v3` | VREF = 2/3 REF, buffered by U9B, the free half of the expo's op amp |
| VRS | | 100 ohm / 10 uF copy of VREF for the audio stages |
| CUTOFF, EXPO | `expo-2t-3v3` | the library's drawing, revalued so CUTOFF_CV = 0 V is no shift (a unipolar DAC drives it directly); the pot sits between two range resistors |
| SVF, RES | `svf-lm13700-3v3` | silicon clamp diodes in place of Schottky; 680 ohm in series with each integrator capacitor |
| VCA, DIRT | `vca-lm13700-3v3` | DIRT pot in the input divider's foot; NULL trimmer on the - input |
| IO, OUTS | | 7-pin header; 1k in series with LP_OUT and BP_OUT |

6 ICs (2 x LM13700, 3 x TLV9002, CJ431; the reference buffer and the expo summer share one
TLV9002), 1 P-FET, 3 transistors, 2 diodes, 3 pots, 1 trimmer, 42 resistors, 16 capacitors,
2 connectors. Every part is in `parts/`.

## Specs and where they stand (simulated)

| Asked for | Result | Figure |
|---|---|---|
| SVF covers 20 Hz-20 kHz | CUTOFF pot spans 10 Hz-43 kHz; 20 Hz at 10 % of travel, 20 kHz at 92 % | |
| Analog circuit <= 10 mA | 1.8 mA at 3.0 V, 3.4 mA at 3.6 V, 5.1 mA at 4.2 V with the cutoff at mid; 9.1 mA worst case (4.2 V, pot at the top, CUTOFF_CV 3.3 V, VCA open: the expo transistor saturated at 2 mA, far past the audio band) | |
| Self-oscillates over the range, sine <= 1 % THD | LP 0.11-0.29 % at 27 C, 0.37 % worst over 0-50 C; 0.56 % with both OTA offsets at the 4 mV data-sheet limit | `doc/07_rebuild_self_oscillation.png` |
| Exponential cutoff, 1st-order temperature compensation, common parts | 0.34 V per octave; compensation is the matched-pair cancellation only (see below) | |
| VCA <= 0.1 % THD, optional dirt | 0.05 % nulled at the filter's own level (2.1 V p-p), 0.06 % at 0 C, 0.08 % with the NULL trimmer left at centre; DIRT takes it to 17 % | `doc/08_rebuild_vca_dirt.png` |
| Control feedthrough minimized | VCA: nulled to under 0.01 mV for a full CV step in the model; the LM13700 data sheet's offset change with bias current puts a real part nearer 3 mV typical, up to 80 mV (review F1/Q1). SVF: LP moves 11 mV DC over the whole sweep in the model, up to 150 mV by the data sheet (review F7) | |
| Holds over 4.2-3.0 V | cutoff moves 1.3 %; sine level, THD and VCA gain do not move | |

Things that do not meet a spec, or meet it with a condition:

- **Temperature.** Q5's Vbe cancels Q6's, so the centre of the range holds: 384 Hz moves
  +/-1.5 % over 0-50 C. The kT/q scale is not compensated, so the ends move: 19 Hz becomes
  14.5 Hz at 0 C and 24 Hz at 50 C; 22 kHz becomes 31 kHz and 16.5 kHz. That is the trade made
  for dropping the compensating multiplier. The pot's spare octave at the top still reaches
  20 kHz at 50 C.
- **BP is not a 1 % sine.** It is 0.2-0.5 % nominal and reaches 1.1 % with worst-case OTA
  offsets. LP is the sine output.
- **Nothing trims the cutoff centre.** The pot's extra octave at each end is the allowance
  for the expo pair's lot-to-lot spread.
- **The sine level follows the clamp diodes:** 0.40-0.87 V peak across the range at 27 C,
  0.30-0.94 V over 0-50 C.
- **The pots' metal frames are left open**; the frame pin is hidden in the symbol and its pads stay on the footprint.
- **An open CV input is not pulled down.** CUTOFF_CV open reads as VREF; VCA_CV open leaves
  the VCA partly on. Both are meant to be driven.

## How it works

**Rails.** Q1 blocks a reversed cell; VCC is the cell behind it, with no series resistor
(simulated with and without 10 ohm: no difference). The CJ431 runs from VCC through R1,
360 ohm, and holds REF at 2.5 V down to a 3.0 V cell (1.2 mA through the 431 there, above its 1 mA minimum). It is most of the cell current at
full charge.

**Expo.** U9A sums the CUTOFF pot (R53) and CUTOFF_CV (R52) about VREF, and R55/R56 scale that
to 18 mV per octave on Q5's base. The pot runs between R50 from REF and R51 to ground, which
centres it so that CUTOFF_CV at 0 V adds nothing and 0 to 3.3 V raises the cutoff 9.7 octaves.
Q5 is an emitter follower at a fixed 14 uA; Q6's base sits on its emitter. Q6's collector
current is Q5's current times the exponential of the base drive, and it feeds both filter OTAs'
bias pins. The library block's own values idle the CV at VREF and give the pot exactly ten
octaves; they were tried on 11/14 and put back.

**SVF.** The data sheet's state-variable loop, with each OTA output going into an op-amp
integrator (U4A, U4B). The OTA outputs sit at VREF, so the low rail costs no swing. RES
turns the damping down. R25 feeds a little BP back through a clamp (R24, D1/D2), more than
the RES pot's foot (R28) leaves as damping, so with RES fully up the loop oscillates and the
clamp sets the level. R26/R27, in series with the integrator capacitors, cancel the op amps'
phase lag, which would otherwise damp the loop at 20 kHz.

**VCA.** One LM13700 half without its linearizing diodes, fed 4 mV at the filter's 1 V peak (R34 100k over R35/R40), into a transimpedance
stage (U6B, R37). U6A and Q4 turn VCA_CV into bias current, referenced to REF. DIRT raises
the input divider's foot, up to 100 mV at the OTA, which drives it into its tanh. The output
cannot exceed bias current x R37, so the level CV still bounds the loudness. The chip's
other half is parked on VRS.

## Why three changes to the library blocks

- **Silicon clamp diodes.** With BAT54s the sine level went from 0.41 V at 0 C to 0.17 V at
  50 C, and nearly died at 20 Hz / 50 C (16 mV): a Schottky's knee moves about 60 mV in
  25 K. With 1N4148WS the level holds within about +/-30 %. The loop signal is larger as a
  result, so the 1:11 input dividers became 1:23 and 1:48.
- **VRS.** Audio return currents into VREF frequency-modulated the expo and put second
  harmonic on the sine at 20 kHz. R4/C5 give the audio stages their own copy.
- **R26/R27.** The op amps' phase lag adds damping that grows with frequency; without the
  lead resistors the loop would not hold its oscillation up to 20 kHz.

## Before building

- The circuit review, `review-2026-11-15-opus.md`: its two blocking findings (R34, R1) and R38 are
  applied. Open from it: how much VCA control feedthrough is acceptable; the level wanted at
  VCA_OUT (about 200 mV p-p now); that the header carries no supply pin; a bench check of the
  cutoff at a 3.3, 3.1 and 3.0 V cell (the TLV9002's input stage hands over near there).

- The drafter's review of every tile, on a machine with the house review set up; then the
  circuit review and the board (`NOTES.md`).
- TI's data sheet recommends 9.5 V minimum for the LM13700. This design relies on the part
  working at 3.0 V. The SPICE model is the transistor-level one filed with the part, built
  on generic transistors; low-rail headroom is where a real part is most likely to differ.
- Integrator nodes (U3 pins 12 and 5, C6, C7) carry tens of nanoamps at 20 Hz. Keep them
  short and guarded.
- NULL (RV3): step VCA_CV 0 to 3.3 V with no audio and trim for no DC step at VCA_OUT.

## Regenerating

    python3 sim/verify.py     # about 15 min; rewrites sim/results.md and the figures in doc/
