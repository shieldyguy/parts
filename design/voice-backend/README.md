# Voice back end: voltage-controlled state-variable filter and VCA on one LiPo cell

The analog back end of a single synthesizer voice. A 3.0–4.2 V cell goes in; audio goes
through a 20 Hz–20 kHz state-variable filter (LP / BP / HP, self-oscillating) and a VCA
with a DIRT control. **There is no boost converter and no charge pump**: one linear
regulator makes 2.8 V and the LM13700s run from that.

**Status: designed and simulated, not built.** Every number below comes from SPICE runs of
the netlist KiCad extracts from these schematics, regulator included (`sim/results.md`).
Nothing has been measured on hardware, and there is no PCB layout.

Open `voice-backend.kicad_pro` in KiCad 9, or read `voice-backend.pdf` (6 pages).
`doc/` holds the figures made along the way and a screenshot of every sheet.

| Sheet | What is on it |
|---|---|
| Voice back end (top) | block diagram, I/O header J2, interfaces, calibration procedure, performance summary |
| Power | reverse-battery FET, 2.5 V reference, op-amp + P-FET regulator to VCC = 2.8 V |
| Bias | VREF (VCC/2) buffer, the servo that sets the linearizing-diode currents |
| Cutoff CV | CV summing, temperature-compensating multiplier (U2B), exponential converter (Q1) |
| SVF | two LM13700 integrators (U1), limiter, resonance, HP summer |
| VCA | LM13700 half (U2A) with DIRT, linear CV-to-current, output amplifier |

## Specs and where they stand

| Asked for | Result (simulated) | Figure |
|---|---|---|
| SVF covers 20 Hz–20 kHz | 15 Hz–24 kHz from the CUTOFF pot; CUTOFF_CV adds 0.33 V/oct on top | `doc/04_tracking_thd.png` |
| Analog circuit ≤ 10 mA | 2.9 mA at 3.0 V, 4.3 mA at 3.6 V, 5.7 mA at 4.2 V; worst case 6.0 mA | |
| Self-oscillates over the full range, sine ≤ 1 % THD | 0.19–0.34 % at the LP output, 15 Hz–14 kHz, 0–50 °C; 0.29 % with both OTA offsets at the 4 mV data-sheet limit | `doc/03_self_oscillation.png` |
| Exponential cutoff, 1st-order temperature compensation, common parts only | within 4 cents of a straight line over 9.8 octaves; drift at 27 °C under 1000 ppm/K anywhere in the range, against 12 500 ppm/K uncompensated at the ends | `doc/05_temperature.png` |
| VCA ≤ 0.1 % THD, optional dirt | 0.02 % nominal, 0.06 % with a typical 0.5 mV device mismatch; DIRT pot takes it to 5 % (14 % with the input 6 dB hot) | `doc/06_vca_dirt.png` |
| Control feedthrough minimized | VCA: trimmed to under 0.1 mV for a full-scale CV step, −82 dB when off; SVF: 7 mV DC over the whole sweep | |
| Holds over 4.2–3.0 V | cutoff moves 0.08 %; THD, level and VCA gain do not move | `doc/02_regulator.png` |

The VCA figure has a condition attached. Its second harmonic is set by how well the
LM13700's linearizing diodes match its input pair, and no external trim reaches that
(RV8 nulls feedthrough, not distortion). The data sheet says 0.1 % needs under 60 mV p-p
across the inputs; this design runs at about 15 mV p-p. So: meets 0.1 % on typical parts
(0.06 % at 0.5 mV mismatch), not on a worst-case one (0.2 % at 2 mV, 0.46 % at 4 mV).

## What changed when the boost converter went

The first version boosted the cell to 5.65 V and added a −5 V charge pump, because TI's
data sheet recommends 9.5 V minimum for the LM13700. On the owner's word that the part
runs from 2.2 V, the supply is now a single 2.8 V linear rail. That removed two switching
converters and their ripple, and cut the cell current by about half at 3.0 V. It cost
headroom, and most of the redesign was about that:

- **Two DC levels.** On 2.8 V the OTA's output works from about 0.8 to 2.0 V, so signals are
  centred on VREF = VCC/2 = 1.40 V. Its input stage needs more: about 1.5 V at room
  temperature and 1.6 V at 0 °C. So the input nodes are held at 1.68 V by sizing the Rb
  resistors against the linearizing-diode current (`doc/01_headroom_2v8.png`).
- **Small signals.** The filter runs at 0.3 V p-p instead of 1 V p-p. The limiter diodes
  sit behind a ×2 stage (U10B) so a silicon diode's 0.3 V knee limits a 0.15 V sine.
- **Integrator 2 is driven differentially** (U10A makes −BP), so its input nodes do not
  move with the signal and stay inside the window.
- **The limiter is AC coupled** (C34, with R78 across the diodes), because BP sits at
  1.40 V and the input node at 1.68 V.
- **The diode-bias reference for the tempco multiplier** is a third of a VBE plus a
  constant (R15/R16/R17), because a whole VBE does not fit under the rail.
- **The VCA's Rb resistors return to a VREF-level node**, not ground, so the input nodes
  stay inside the window as DIRT starves the diodes.

## How it works, briefly

**Rail.** A CJ431 makes 2.5 V; U8B and the P-FET Q9 regulate VCC to 2.80 V. Dropout is a
few millivolts, so VCC holds down to a 2.85 V cell. Everything hangs from VCC and VREF.

**Integrators.** Each LM13700 half is used with its linearizing diodes, and the diodes are
fed from a current source (not the usual resistor). That makes the stage a translinear
current multiplier: gain = IABC / ID, with no kT/q in it. The cutoff has no temperature
term of its own, and an offset shows up as a fixed DC shift instead of one that moves with
the cutoff.

**Temperature compensation.** The expo pair needs a base drive proportional to absolute
temperature. The CV current goes through the fourth OTA half, again as IABC / ID, but here
ID is derived from a VBE (Q4A), so it falls 0.33 %/K, which to first order is 1/T. The
multiplier's gain therefore rises 0.33 %/K and cancels kT/q. No tempco resistor, no
thermistor. It is exact at one temperature (27 °C by choice of R17) and second-order
either side.

**Self-oscillation.** With the RES pot fully clockwise the damping is zero and R45 adds
positive feedback, more than any parasitic loss in the loop. D2/D3 add damping back above
about 0.13 V. Two integrators filter what the limiter injects, so the LP sine stays near
0.2–0.3 % THD.

**VCA and dirt.** Same linearized stage. The DIRT pot lowers the diode current: the
predistortion fades and the transfer bends from linear to tanh while the gain rises. The
output can never exceed IABC × R86, so the level CV still bounds the loudness. On this
rail the dirt range is modest: about 5 % THD at nominal level, 14 % driven 6 dB harder.

## Things to know before building

- **Not verified on hardware.** The LM13700 model is the transistor-level one filed with
  the part (`parts/LM13700MX_NOPB/spice`), built on generic transistors. Headroom on a
  2.8 V rail is where a real part is most likely to differ from it. Check the input-node
  voltage (1.68 V) and the output swing first; R46/R47 and R52/R53 move the input level.
- **TI's data sheet does not cover this supply.** It recommends 9.5 V minimum. This design
  relies on the part working at 2.8 V.
- **Temperature.** Simulated 0–50 °C. The sine amplitude follows the diode knee: about
  0.22 V peak at 0 °C, 0.17 V at 27 °C, 0.11 V at 50 °C.
- **Pivot drift depends on 1 % resistors.** R29/R39 must match the CV-summing resistors in
  parallel; each 1 % of mismatch adds roughly 300 ppm/K at the pivot.
- **The 2.5 V reference** is fed straight from the cell through 430 Ω: 1.2 mA at 3.0 V
  (the CJ431 needs 1 mA worst case), 4 mA at 4.2 V. It is most of the cell current at full
  charge. A series reference would save it; there is none in the library.
- **Integrator nodes** (U1 pins 5 and 12, C31, C32) carry down to 50 nA. Keep them short,
  guard them, and keep flux off them.
- **The VCA trim (RV8) covers about ±2 mV of offset.** A part worse than that needs R84
  changed.
- **The limiter takes about a second to settle** after power-up (C34 with R78); the sine
  carries a little second harmonic until then.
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

Every part is from `parts/` (`bom.csv`, all with LCSC ids). The `parts find` tool was not
available in this session, so the search was done over the same `part.json` records
directly (`tools/common.py` picks resistors and capacitors by value).

## Regenerating

    python3 tools/build.py        # schematics, GS.kicad_sym, lib tables
    python3 tools/bom.py          # bom.csv, checks every MPN and footprint exists in the library
    python3 sim/verify.py         # ~15 min; rewrites sim/results.md and doc/ figures from the drawn netlist
    tools/shots.sh                # screenshots of every sheet into doc/

The schematics are generated by the scripts in `tools/` (one per sheet). They open and
edit normally in KiCad, but hand edits are lost if `build.py` is run again.
