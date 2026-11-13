# Voice back end: voltage-controlled state-variable filter and VCA on one LiPo cell

The analog back end of a single synthesizer voice. A 3.0–4.2 V cell goes in; audio goes
through a 20 Hz–20 kHz state-variable filter (LP / BP / HP, self-oscillating) and a VCA
with a DIRT control.

**Status: designed and simulated, not built.** Every number below comes from SPICE runs of
the netlist KiCad extracts from these schematics (`sim/results.md`). Nothing has been
measured on hardware, and there is no PCB layout.

Open `voice-backend.kicad_pro` in KiCad 9, or read `voice-backend.pdf` (6 pages).

| Sheet | What is on it |
|---|---|
| Voice back end (top) | block diagram, I/O header J2, interfaces, calibration procedure, performance summary |
| Power | reverse-battery FET, TPS61040 boost to 5.65 V, RC + HT7550 LDO to +5 V, ICL7660A to −5 V |
| Bias | VREF (2.5 V) buffer, the servo that sets every linearizing-diode current (207 µA) |
| Cutoff CV | CV summing, temperature-compensating multiplier (U2B), exponential converter (Q1) |
| SVF | two LM13700 integrators (U1), amplitude limiter, resonance, HP summer |
| VCA | LM13700 half (U2A) with DIRT, linear CV-to-current, output amplifier |

## Specs and where they stand

| Asked for | Result (simulated) | How |
|---|---|---|
| SVF covers 20 Hz–20 kHz | 16.7 Hz–23.8 kHz from the pot alone, or from 0–3.3 V of CV | expo converter spans 0.08–113 µA per OTA |
| Analog circuit ≤ 10 mA | 5.0 mA typical, 8.3 mA worst case (20 kHz cutoff, VCA fully open, 3.0 V cell) | see *Supply current* |
| Self-oscillates over the full range, sine ≤ 1 % THD | 0.17–0.25 % at the LP output, 17 Hz–24 kHz, 0–50 °C; 0.93 % with both OTA offsets at the 4 mV data-sheet limit and untrimmed | soft diode limiter acting on a 5 % positive-feedback margin |
| Exponential cutoff, 1st-order temperature compensation, common parts only | within 6 cents of a straight line over 10.5 octaves; drift at 27 °C cut from 2300 to about 60 ppm/K per octave | spare LM13700 half as a multiplier whose gain rises with T; no tempco resistor, no thermistor |
| VCA ≤ 0.1 % THD, optional dirt | 0.03 % nominal, 0.09 % with a typical 0.5 mV device mismatch; DIRT pot takes it smoothly to 13 % | linearizing diodes at a quarter of the data sheet's 0.1 % level; DIRT starves the diodes |
| Control feedthrough minimized | VCA: trimmed to < 1 mV for a full-scale CV step; SVF: 8 mV DC over the whole 10-octave sweep | constant diode bias + per-OTA null trimmers |
| Holds over 4.2–3.0 V | no dependence: everything runs from regulated +5 V / −5 V | boost + LDO |

The VCA figure has a condition attached. Its second harmonic is set by how well the
LM13700's linearizing diodes match its input pair, and no external trim reaches that
(RV8 nulls feedthrough, not distortion). Simulated: 0.03 % for a matched part, 0.09 % at
0.5 mV mismatch (the data sheet's typical offset), 0.29 % at 2 mV, 0.57 % at the 4 mV
limit. The data sheet says 0.1 % needs under 60 mV p-p across the inputs; this design
runs at 16 mV p-p. So: meets 0.1 % on typical parts, not guaranteed on a worst-case one.

## How it works, briefly

**Rails.** The LM13700 is rated from 9.5 V total (TI data sheet §6.2), so one cell is not
enough. A TPS61040 boosts to 5.65 V, an RC filter and a 2.5 µA-quiescent LDO make a clean
+5 V, and an ICL7660A inverts that to −5 V for the OTAs' negative pins only (under 1 mA).
Everything else lives between +5 V and ground on rail-to-rail op-amps, centred on VREF.

**Integrators.** Each LM13700 half is used with its linearizing diodes, and the diodes are
fed from a current source (not the usual resistor). That makes the stage a translinear
current multiplier: gain = IABC / ID, with no kT/q in it. Three things follow: the
integrators take 1 V p-p without tanh distortion, the cutoff has no temperature term of its
own, and an offset shows up as a fixed DC shift instead of one that moves with the cutoff.

**Temperature compensation.** The expo pair needs a base drive proportional to absolute
temperature. The CV current goes through the fourth OTA half, again as IABC / ID, but here
ID is one VBE across a resistor (Q4, R30). VBE/R falls 0.33 %/K, which to first order is
1/T, so the multiplier's gain rises 0.33 %/K and cancels kT/q. It is exact at one
temperature (27 °C by choice of R31) and second-order either side.

**Self-oscillation.** With the RES pot fully clockwise the damping is zero and R45 adds 5 %
positive feedback, more than any parasitic loss in the loop. D2/D3 with 47 k in series add
damping back above about 0.4 V. Because the limiter only has to absorb 5 %, and two
integrators filter what it injects, the LP sine stays near 0.2 % THD.

**VCA and dirt.** Same linearized stage. The DIRT pot lowers the diode current: the
predistortion fades, R85 across the inputs takes over, and the transfer bends from linear
to tanh while the gain rises. The output can never exceed IABC × R86, so the level CV still
bounds the loudness.

## Supply current

| Cutoff | +5 V rail | Cell at 3.0 V | Cell at 4.2 V |
|---|---|---|---|
| up to ~1 kHz, VCA closed | 2.1 mA | 5.0 mA | 3.6 mA |
| 16 kHz, VCA closed | 2.8 mA | 6.7 mA | 4.8 mA |
| 20 kHz, VCA fully open | 3.5 mA | 8.3 mA | 5.9 mA |

Cell current assumes 80 % boost efficiency, which is the largest uncertainty here: the
TPS61040 data sheet gives 70–85 %. At 70 % the worst case is 9.5 mA.

## Things to know before building

- **Not verified on hardware.** The LM13700 model is the transistor-level one filed with
  the part (`parts/LM13700MX_NOPB/spice`), which is built on generic transistors; offsets
  were injected by hand to test tolerance. Op-amps are single-pole macromodels.
- **Boost ripple.** The TPS61040 is a PFM converter; at these loads it pulses at roughly
  5–40 kHz. R3/C5 and the LDO are there to keep that off +5 V, but it was not simulated.
  Lay the converter out away from the integrator nodes.
- **−5 V margin.** With the LDO at its 4.85 V minimum the charge pump gives about −4.76 V,
  just inside the LM13700's 4.75 V recommendation.
- **Temperature range.** The LM13700 is a 0–70 °C part. Compensation was checked 0–50 °C.
- **Integrator nodes** (U1 pins 5 and 12, C31, C32) carry down to 80 nA. Keep them short,
  guard them, and keep flux off them.
- **Trimmers are single-turn** (the only kind in the library). RV8 moves the VCA
  feedthrough about 4 mV per 1 % of travel, so it needs a careful hand.
- **Unused Darlington buffers** in U1 and U2 are left open (marked no-connect).

## Calibration

On the top sheet. Six steps, a DMM and a frequency counter; about ten minutes.

## About the symbols

The stock `kicad/GS.kicad_sym` draws every unit of a multi-unit part on top of each other
(the dual op-amp's two halves, the LM13700's five units), so those parts cannot be placed
from it. `tools/gslib.py` rebuilds each symbol from the part's own `part.json`, splitting
units the way its `units` block says, and keeps the stock Value / Footprint / LCSC / MPN.
The result is the project-local `GS.kicad_sym` beside the sheets. Footprints come from the
main library through `${GS_LIB}`. The stock library itself is untouched; fixing its export
would be the better long-term answer.

Every part is from `parts/` (`bom.csv`: 142 parts, 67 lines, all with LCSC ids). The
`parts find` tool was not available in this session, so the search was done over the same
`part.json` records directly (`tools/common.py` picks resistors and capacitors by value).

## Regenerating

    python3 tools/build.py        # schematics, GS.kicad_sym, lib tables
    python3 tools/bom.py          # bom.csv, checks every MPN and footprint exists in the library
    python3 sim/verify.py         # ~10 min; rewrites sim/results.md from the drawn netlist

The schematics are generated by the scripts in `tools/` (one per sheet). They open and
edit normally in KiCad, but hand edits are lost if `build.py` is run again.
