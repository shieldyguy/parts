# Voice back end: state-variable filter and VCA on one LiPo cell

The analog back end of a single synthesizer voice. A 3.0–4.2 V cell goes in; audio goes
through a 20 Hz–20 kHz state-variable filter (LP and BP out, self-oscillating) and a VCA
with a DIRT control. There is no boost converter and no regulator: the LM13700s and op
amps run straight from the cell, and everything that sets a frequency or a level hangs
from a 2.5 V reference.

**Status: designed and simulated, not built; the drawing is unsigned.** The design is
the circuit file `docs/voice-backend.txt`. It was made by `sch paste` of the four library
blocks, then revalued and extended with `sch add`, so the library's drawings carry over
(`build/sch/`, tiles in `doc/09`-`14`). **No tile is signed.** An earlier review pass in this folder recorded two signatures that
were not sound (a hand-placed tile, and one re-asked until it passed); that hand-placed
power tile is gone. Power is now three small library blocks pasted in, each drawn by the
placer with no hand moves: `powerin-lipo-pfet` (cell connector and reverse-polarity FET),
`rail-rc` (the 10 ohm / 10 uF rail filter) and `vref-cj431-2v5` (the 2.5 V shunt
reference). `sch regress` over the library against tools main: 140 of 143 drawings
identical, the three that moved are these blocks. All three needed placer work, kept as `docs/tools-placer.patch` and pushed as the
`claude/voice-backend-library-local` branch of tools: a made rail that is a whole tile is
drawn as a row when it is a series filter (supply at the left, the part lying, the rail's
symbol over its capacitor) and as a column when it is a shunt reference (supply, feed,
node, shunt, ground, with the rail and its capacitor in the next column),
and a connector's pass FET lies on the connector's row with its gate down to ground
(`doc/17_power_blocks.png`). Still to do in the drawing: EXPO, SVF and VCA carry the small
items listed in `build/sch/review.txt`, and the refdes numbers have gaps from re-pasting.

KiCad's ERC runs on the house KiCad build (10.99.0, release
build-cc03ecfd7dfe): the netlist agrees with the circuit file on all 52 nets, and 10 findings
remain, all of kinds the signed library blocks carry too (six rails with no power-output
pin, four off-grid ends at the LM13700's buffer pins).

To paste, three library blocks (vref, expo, svf) had to be rebuilt and pulled locally
against the TLV9002's new supply unit; that change is not in the tools repository. The
tile PNGs were rendered through a stand-in for `rsvg-convert` (headless Chromium).

Every number below is from SPICE runs of that circuit file (`sim/results.md`). Nothing
has been measured on hardware.

## What it is built from

Four of the library's blocks, revalued for a cell instead of a 3.3 V rail:

| Block | From | What changed |
|---|---|---|
| POWERIN, RAIL, REF2V5 | `powerin-lipo-pfet`, `rail-rc`, `vref-cj431-2v5` (new, unsigned) | reverse-battery FET; 10 ohm / 10 uF rail; CJ431 makes REF 2.5 V |
| VREF | `vref-tlv9002-3v3` | VREF = 2/3 REF, buffered; VRS is a filtered copy of VREF for the audio stages |
| EXPO | `expo-2t-3v3` | the NPN + PNP pair as is; CUTOFF pot and CUTOFF_CV sum about VREF from REF |
| SVF | `svf-lm13700-3v3` | silicon clamp diodes in place of Schottky; 680 Ω in series with each integrator capacitor |
| VCA | `vca-lm13700-3v3` | DIRT pot in the input divider's foot; NULL trimmer on the − input |

6 ICs (2 × LM13700, 3 × TLV9002, CJ431; the reference and the expo summer share one TLV9002), 4 transistors, 2 diodes, 3 pots, 1 trimmer,
47 resistors, 16 capacitors. Every part is in `parts/`.

## Specs and where they stand (simulated)

| Asked for | Result | Figure |
|---|---|---|
| SVF covers 20 Hz–20 kHz | CUTOFF pot spans 9 Hz–32 kHz; 20 Hz at 11 % of travel, 20 kHz at 95 % | |
| Analog circuit ≤ 10 mA | 1.4 mA at 3.0 V, 2.7 mA at 3.6 V, 4.0 mA at 4.2 V; 4.3 mA worst case | |
| Self-oscillates over the range, sine ≤ 1 % THD | LP 0.11–0.26 % at 27 °C, 0.35 % worst over 0–50 °C; 0.57 % with both OTA offsets at the 4 mV data-sheet limit | `doc/07_rebuild_self_oscillation.png` |
| Exponential cutoff, 1st-order temperature compensation, common parts | 0.34 V per octave; compensation is the matched-pair cancellation only (see below) | |
| VCA ≤ 0.1 % THD, optional dirt | 0.06 % nulled, 0.09 % with the NULL trimmer left at centre; DIRT takes it to 17 % | `doc/08_rebuild_vca_dirt.png` |
| Control feedthrough minimized | VCA: nulled to under 0.2 mV for a full CV step; SVF: LP moves 10 mV DC over the whole sweep | |
| Holds over 4.2–3.0 V | cutoff moves 1.3 %; sine level, THD and VCA gain do not move | |

Things that do not meet a spec, or meet it with a condition:

- **Temperature.** Q2's Vbe cancels Q3's, so the centre of the range holds: 419 Hz moves
  ±2 % over 0–50 °C. The kT/q scale is not compensated, so the ends move: 19 Hz becomes
  14 Hz at 0 °C and 23 Hz at 50 °C; 17 kHz becomes 24 kHz and 13 kHz. That is the
  trade made for dropping the compensating multiplier.
- **BP is not a 1 % sine.** It is 0.2–0.5 % nominal and reaches 1.1 % with worst-case
  OTA offsets. LP is the sine output.
- **Nothing trims the cutoff centre.** The pot's extra octave at each end is the
  allowance for the expo pair's lot-to-lot spread.
- **The sine level follows the clamp diodes:** 0.40–0.75 V peak across the range at
  27 °C, 0.30–0.90 V over 0–50 °C.

## How it works

**Rails.** Q1 blocks a reversed cell. R1/C1 feed VCC. The CJ431 runs from the cell through
470 Ω and holds REF at 2.5 V down to a 3.0 V cell. It is most of the cell current at full
charge.

**Expo.** U2B sums the pot and CUTOFF_CV about VREF and R11/R12 scale that to 18 mV per
octave on Q2's base. Q2 is an emitter follower running at a fixed 14 µA; Q3's base sits
on its emitter. Q3's collector current is Q2's current times exp of the base drive, and
it feeds both filter OTAs' ABC pins.

**SVF.** The data sheet's state-variable loop, with each OTA output going into an op-amp
integrator. The OTA outputs sit at VREF, so the low rail costs no swing. RES turns the
damping down. R27 feeds a little BP back through a clamp (R25, D1/D2), more than the
RES pot's foot (R26) leaves as damping, so with RES fully up the loop oscillates and the
clamp sets the level. R45/R46 cancel the op amps' phase lag, which would otherwise damp
the loop at 20 kHz.

**VCA.** One LM13700 half without its linearizing diodes, fed 4 mV, into a
transimpedance stage. U6A and Q4 turn VCA_CV into ABC current, referenced to REF. DIRT
raises the input divider's foot, up to 100 mV at the OTA, which drives it into its tanh.
The output cannot exceed ABC current × R42, so the level CV still bounds the loudness.

## Why three changes to the library blocks

- **Silicon clamp diodes.** With BAT54s the sine level went from 0.41 V at 0 °C to
  0.17 V at 50 °C, and nearly died at 20 Hz / 50 °C (16 mV): a Schottky's knee moves
  about 60 mV in 25 K. With 1N4148WS the level holds within ±20 %. The loop signal is
  larger as a result, so the 1:11 input dividers became 1:23 or 1:48.
- **VRS.** Audio return currents into VREF frequency-modulated the expo and put second
  harmonic on the sine at 20 kHz. R47/C16 give the audio stages their own copy.
- **R45/R46.** The op amps' phase lag adds damping that grows with frequency; without
  the lead resistors the loop would not hold its oscillation up to 20 kHz.

## Before building

- Close the three open tiles in `build/sch/review.txt`.
- TI's data sheet recommends 9.5 V minimum for the LM13700. This design relies on the part
  working at 3.0 V. The SPICE model is the transistor-level one filed with the part, built
  on generic transistors; low-rail headroom is where a real part is most likely to differ.
- Integrator nodes (U3 pins 12 and 5, C5, C6) carry tens of nanoamps at 20 Hz. Keep them
  short and guarded.
- NULL (RV4): step VCA_CV 0 to 3.3 V with no audio and trim for no DC step at VCA_OUT.

## Regenerating

    python3 sim/verify.py     # about 15 min; rewrites sim/results.md and the figures in doc/
