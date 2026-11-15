# rdco designs (eight-voice resonant DCO)

Start at `BRIEF.md` (what it is, the rulings, what is open; its newest State entry first).

- `2026-11-13-resonant-dco/` -- the circuit in simulation. Two cores live in it: the 11/13 one
  (±6 V rails, a stand-in exponential converter; `sh run_all.sh`, results in `evidence/results`)
  and the board's (the house 3.3 V core, Chris's converter, 160 MHz timers; `sh run_all33.sh`,
  results in `evidence/results33`, sounds in `audio/core33`). `README.md` is the 11/13 account,
  `WALKTHROUGH.md` the same in pictures. Its netlists are hand-written ngspice.
- `2026-11-15-rdco-voice/` -- one voice as a house circuit file, drawn by `sch`.
- `2026-11-15-rdco-res/` -- the resonance pair (one LM13700 for two voices).
- `2026-11-15-rdco/` -- the board: `docs/compose.py` writes `docs/rdco.txt` from the dsp-g474's
  circuit file and the two blocks above; `kicad/` the sheet (handed over unsigned) and the board;
  `docs/repeat.py` copies one placed block's arrangement onto its siblings; `docs/pictures/`.
- `review.sh` -- the tools' drafter and layout agent from a shell (`sh ../review.sh sch .`).

## For the next session

The cloud machine: `bash ~/tools/cloud/bootstrap.sh` (24 s when the repos are
attached), then `. /opt/gs/env.sh`. Repos used, all shieldyguy: tools, kicad,
parts (this one; work on branch `claude/fervent-franklin-5b0cp0`), and
read-only dsp-g474 (the board to be compatible with: `design/BRIEF.md`,
`design/2026-10-06-dsp-g474/docs/dsp-g474.txt`), lakehouse-dsp (the H7
original) and legs (the 3.3 V synth blocks' simulations:
`design/2026-09-19-legs/sim/env500/exposs.lib`, `svf33m.lib`).

Where the pieces are in tools: `skills/robbie/SKILL.md` (the map),
`docs/process.md` (a board, brief to order), `docs/rulings.md`,
`pcb/docs/sections.md` and `routing.md`, `library/blocks/`.

What takes long on this board (4 MB, 531 parts): `sch build` 9.5 minutes; every `pcb` verb that
writes about 15 s; `pcb propose --block` a minute for a small block, 12 minutes for a voice (so
a voice is placed once and copied). Never run two verbs on the board at once.
