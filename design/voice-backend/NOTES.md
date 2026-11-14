# Working notes: voice back end

State as of 2026-11-14, written so a fresh session can pick this up. The README is
behind these notes in places; where they disagree, these are right.

## Where things live

- Design: `parts` repo, folder `design/voice-backend/`. Circuit file `docs/voice-backend.txt`
  is the design. Merged to `main` on 11/14.
- Placer and checker changes, and the two new library blocks (`powerin-lipo-pfet`,
  `vref-cj431-2v5`): `tools` repo, merged to `main` on 11/14. The patch copies that used to
  sit in `docs/` are gone; the history is in `tools`.
- `sch regress` of that merge against the main before it: 137 of 143 library drawings
  identical. The six that move are the new blocks and, from the PNP default, highside-50ma,
  powerin-protected-rail and svf-bjt-3v3 (their stored, signed drawings are untouched until
  someone rebuilds them).

## Setting up a container to work on it

    git clone parts, tools, lcsc2altium into /home/user    (or: bash ~/tools/cloud/bootstrap.sh)
    cd /home/user/tools && python3 -m venv --system-site-packages .venv
    .venv/bin/pip install -q --no-deps --no-build-isolation -e sch -e sim \
        -e ../lcsc2altium/packages/easyeda-parser -e ../lcsc2altium/packages/lcsc2diptrace \
        -e ../lcsc2altium/packages/lcsc2kicad
    bin/setup-kicad --no-apt        # the house KiCad build, 10.99.0
    export PATH=/home/user/tools/bin:/home/user/tools/.venv/bin:$PATH TOOLS_VENV=/home/user/tools/.venv \
           PARTS_REPO=/home/user/parts GS_LIB=/home/user/parts/kicad \
           KICAD_CLI=/home/user/tools/vendor/kicad-install-linux/kicad-gs/kicad-cli KICAD11_CLI=$KICAD_CLI

Two things the cloud container lacks, replaced by small stand-ins that were kept only in a
scratch folder (rewrite them if needed): `rsvg-convert` (headless Chromium via Playwright;
`sch` calls it as `rsvg-convert -b white [-z N] IN -o OUT` and `-f pdf IN -o OUT`) and
`rsync` (`sch regress` calls `rsync -a --exclude X ... SRC/ DST/`).

Commands used all the time:

    sch build docs/voice-backend.txt --for kicad      # --force if it says the sheet changed
    sch rebuild . --block NAME                         # one block redrawn by the placer
    sch rules . --tile block-NAME                      # the placer's rule check on one tile
    sch regress --base HEAD -j 4                       # every library circuit, old sch against new
    (cd sim && python3 bench.py)                       # quick check; verify.py is the full run, ~15 min

## The circuit now

Thirteen blocks, each drawn by the placer with no coordinate moves:

| Block | What | From |
|---|---|---|
| POWERIN | cell connector J1, reverse-polarity P-FET Q1 on the row, 10 uF bulk | `powerin-lipo-pfet` (new) |
| REF2V5 | CJ431 shunt U1, 470 ohm feed, 10 uF | `vref-cj431-2v5` (new) |
| VREF | 2/3 REF divider and follower U9B (the expo package's free half) | `vref-tlv9002-3v3`, redrawn |
| VRS | 100 ohm + 10 uF copy of VREF for the audio stages | made-rail row |
| CUTOFF | cutoff pot between R50 5.6k to REF and R51 30k to ground | pot block |
| EXPO | summer U9A and the two-transistor expo Q5/Q6 | `expo-2t-3v3` pasted as drawn, R52-R57 revalued |
| SVF | LM13700 + TLV9002 state-variable filter | `svf-lm13700-3v3`, redrawn |
| RES | resonance pot and its 560 ohm foot | pot block |
| VCA | LM13700 half, servo, output stage, NULL trimmer | `vca-lm13700-3v3`, redrawn |
| NULL | the VCA's offset trimmer | pot block |
| DIRT | DIRT pot as a rheostat with 360 ohm | pot block |
| IO | 7-pin header | |
| OUTS | 1k in series with LP_OUT and BP_OUT | |

The expo on 11/14: the library's `expo-2t-3v3` was pasted with its own values and simulated
(pot alone 19.6 Hz to 20.7 kHz with 47 pF integrators, CUTOFF_CV idling at VREF). Chris chose
the revalued set back for the 0 V idle and the pot's spare octaves; the library's new drawing
stays. The refdes are no longer in block order (U9, Q5/Q6, R50-R58, C17 are the paste's).

Parts removed since the first simulated version, and why (their numbers at the time):

- 10 ohm rail resistor (and the `rail-rc` block): simulated with and without, no change.
- A 68k offset from REF into the summer: folded into the pot's range resistors.
- 10k pulldowns on CUTOFF_CV and VCA_CV: the CVs are always driven.
- The pots' frame pins came off ground: the library leaves them open, and drawn grounded the
  frame pin crowded pin 3.

Numbers, 3.6 V, 27 C: pot 0 / 0.5 / 1 gives 9.7 Hz / 384 Hz / 43 kHz; LP 0.19 % THD at mid;
cell 2.7 mA with the op amps' own current counted. CUTOFF_CV 2.95 octaves per volt from 0 V.

## What is not done

1. **Full verification: done 11/14** on the current circuit (`sim/results.md`, figures 07/08).
   Every spec met in simulation; the README's table is from this run.
2. **Rule findings: none.** All eleven tiles pass `sch rules` (11/14). The four that were open:
   DIRT's wiper tie is now drawn by the placer with one bend; the other three were the checker's
   to learn (a pass FET's bulk hangs from its row; an amplifier's own reference input keeps its
   symbol by the pin; a row that runs through series parts to a flag is a flagged row).
3. **Drafter review (sch_review, run here with `claude -p`), twelve rounds on 11/14.** Signed, 9 of
   13: POWERIN, REF2V5, VRS, CUTOFF, EXPO (the library block's own signature), NULL, DIRT, IO, OUTS.
   VREF and VCA were signed too, then redrawn for a rule tools main added the same day (a bypass
   cap's ground level with its supply unit's) and came back with new asks. Open, last words:
   - SVF: R17's value below the part like R14's. Drawn that way its label box overlaps R15's and
     KiCad's export draws both parts' text twice (it looks bold), so the labels are stacked above.
     The placer lets two parts' label boxes overlap and the checker has no rule for it;
     `sch edit "text REF DX DY"` records nothing on a placer-drawn passive.
   - RES: the wire between the pot and R28 is twice the others; it wants R28 moved up.
   - VCA: the VCA_INP flag hangs on a short hook under U5B's + input; inline or straight down.
   - VREF: C3 leaves the divider's tap to the left instead of standing beside R3. (The round
     before it asked for the VREF symbol in line on the output row; a reference symbol hangs.)
   Each round the first ask was applied where a verb or a placer rule could, and the drafter then
   named another; none of these four is a rule failure.
   What changed along the way: the pots stand (a placer rule), their frame pin is hidden and their
   symbols are boxes like the resistors (parts library), the VREF symbol leaves along the
   follower's output row, the header, output resistors and NULL trimmer are tiles of their own.
   The VCA servo's feedback (R31 off Q4's emitter) is drawn by the rule tools main added on 11/14.
4. **Refdes renumbered 11/14** in block order (J1 Q1 C1 the cell, R1 U1 C2 the 2.5 V
   reference, then VREF, VRS, CUTOFF, EXPO, SVF, RES, VCA, DIRT, IO). NULL is now RV3 and DIRT
   RV4; the expo pair is Q2/Q3; the VCA's source is Q4. Older notes and commit messages use
   the old numbers.
5. **README** rewritten 11/14 against the renumbered circuit and the fresh results.
6. **The three new library blocks are unsigned**, and vref/expo/svf in the tools branch
   were rebuilt locally against the TLV9002 supply unit, also unsigned.
7. **PNP default reaches seven other library blocks** if they are rebuilt (expo-rail and
   its fixture, expo-single-supply, expo-ss-3v3, highside-50ma, powerin-protected-rail,
   svf-bjt-3v3). Chris has seen four of them small; svf-bjt-3v3 not looked at.
8. In this container 18 of the tools repo's `sch` tests fail (pcb, mcp server, status, frozen
   parts); the same 18 fail on tools `main` here, so they are the container's, not the branch's.

## Placer changes on the tools branch, in order

Each was regressed with `sch regress`; unless noted, 143 of 143 library drawings identical.

- A made rail may be the whole tile; drawn as a row for a series filter (supply left,
  part lying, rail symbol over its capacitor) and as a column for a shunt reference
  (supply, feed, node, shunt, ground; rail and capacitor in the next column). A three-pin
  part on the node and ground only (a 431 with its reference tied) hangs as two terminals.
- A whole-tile made rail may be fed from a reference (VRS from VREF).
- A connector's pass element (FET, gate on ground) lies on the connector's row; the
  rail's bulk hangs from that row.
- An upward reference symbol's name stands past its triangle.
- A PNP stands emitter up by default (yields to a `face` line or an emitter on plain
  ground); a downward reference on an upward pin is turned over. Moves 8 library drawings.
- Two-part feedback (C with R in series): no flag on the output it leaves; the link into
  a bare input ends on the return's corner; a second riser stands two grids out; an outer
  return tees off the riser already there; the output's flag stands in line past the
  last riser.
- A follower that makes its rail (three-pin op-amp unit only) shows its loop.
- A side pin tied to the part's own top or bottom pin (a rheostat's end on its wiper) rises
  from its tip and turns once onto that pin's wire.
- Returns over the path share a lane's line when they never stand over the same stretch (the
  second integrator's capacitor sits level with the first's, not two lanes up).
- Checker: a second chain in parallel on an end pin is a tee beside the pin's column (expo-rail's
  C3 across R1, once its PNP stands emitter up).
- Checker: a pass element's bulk hangs from the element's row; an amplifier's own input on a
  reference is not on the hangs' ground baseline; a row running through series parts to a
  flag on the row counts as flagged.

## Things learned the hard way

- Bring a library block in with `sch paste`, never by retyping it. After a parts-library
  symbol change a block needs `sch build` then `sch pull` twice before it will paste.
- When a tile looks wrong, `sch rebuild --block` with the current placer first; fix the
  placer or the circuit, not coordinates. Pots drew best as their own small blocks.
- Run `sch regress` after every placer change. It caught two real breaks.
- `sch build` refuses when the sheet on disk differs from the layout; after restoring a
  layout by hand use `--force`, or the committed sheet is the old one.
- The simulation reads the circuit file directly (`sim/ckt.py`); it strips the pasted
  blocks' net prefixes (SVF_, EXPO_, POWERIN_) and maps B/E/C pin names.
- `claude -p` works in the cloud container, so the tool's drafter can run, but its
  second "ruled" pass sees no picture and overruled every objection; treat it as
  advisory.
