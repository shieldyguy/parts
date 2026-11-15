# rdco designs (eight-voice resonant DCO)

Start at `BRIEF.md` (what it is, the rulings, what is open).

- `2026-11-13-resonant-dco/` -- the circuit proven in simulation, on ±6 V rails
  with a stand-in exponential converter. `README.md` is the account,
  `WALKTHROUGH.md` the same in pictures, `sh run_all.sh` reruns every check.
  Its netlists are hand-written ngspice, not house circuit files.
- The board itself has no folder yet. When it does it is
  `YYYY-MM-DD-rdco/` beside this file with `docs/rdco.txt`, `kicad/`, `build/`.

## For the next session (written 11/15)

The cloud machine: `bash ~/tools/cloud/bootstrap.sh` (24 s when the repos are
attached), then `. /opt/gs/env.sh`. Repos used, all shieldyguy: tools, kicad,
parts (this one; work on branch `claude/fervent-franklin-5b0cp0`), and
read-only dsp-g474 (the board to be compatible with: `design/BRIEF.md`,
`design/2026-10-06-dsp-g474/docs/dsp-g474.txt`), lakehouse-dsp (the H7
original) and legs (the 3.3 V synth blocks' simulations:
`design/2026-09-19-legs/sim/env500/exposs.lib`, `svf33m.lib`).

Where the pieces are in tools: `skills/robbie/SKILL.md` (the map),
`docs/process.md` (a board, brief to order), `docs/rulings.md`,
`library/blocks/{svf-lm13700-3v3,expo-ss-3v3,stm32g474rbt3-core,...}`.

Order of work from here:
1. Chris's answers to Open 1 and 2 in the brief.
2. One voice on the house core in simulation: svf-lm13700-3v3's integrators
   with reset switches, EXPOSS as the converter, VREF = VDDA/2, the firmware's
   servo closed around it (`2026-11-13-resonant-dco/tools/bench.py` takes a
   `deck=`). Then the 11/13 evidence rerun on it.
3. The pin plan against the dsp-g474's 19 held pins
   (`2026-11-13-resonant-dco/mcu/pins.py`), at 160 MHz with a crystal.
4. The circuit file `docs/rdco.txt` from pasted blocks, then `sch`, the
   reviewer, `pcb`, by `~/tools/docs/process.md`.
