# The parts library

One directory per manufacturer part number, exactly as it appears in the
netlist. Slashes and spaces become underscores in the directory name;
`pins.md` records the real one.

A pin's name and number come from the maker's drawing, never inferred
from pin spacing or a lookalike footprint; a panel part's footprint
origin is its panel feature (Chris, 10/3).

    NE556DR/
        pins.md            the electrical envelope, from the datasheet
        datasheet.pdf      (not in git; re-fetchable)
        part.json          the parsed JLC part: symbol, footprint, 3D metadata,
                           lcsc id, how it was filed  (`parts get`)
        symbol/symbol.svg  derived by `parts render`; for looking at
        footprint/footprint.svg
        model/NE556DR.step (not in git; `parts get --refresh` brings it back)
        export/            EDA library files from part.json (`parts export`)

A part JLC does not carry is filed quarantined (9/30): `parts adopt
SHEET.kicad_sch REF [--name MPN] [--step FILE]` takes the symbol from the
sheet's own lib_symbols entry and the footprint from the .kicad_mod beside
it (sch.part_adopt), writes the same part.json, and marks
`_filed.quarantine`: no datasheet, no envelope, no STEP until a person
clears it. `parts find` prints such a part as QUARANTINED. The Ryco relay
(A102CS12VDC) and the Deutsch DT15-12PA came in this way from the Altium
import; everything with an LCSC id goes through `parts get`.

`parts` is the only thing that talks to JLC, and since 8/30 filing is
EDA-neutral: `parts get C7427` runs lcsc-part (fetch, parse, pcbparts.dev
enrichment, STEP, seat), files the part.json and STEP it wrote, and draws
the SVGs via `sch symbol` / `sch footprint`. An MPN and an LCSC id are
interchangeable on every verb. `sch` reads part.json and never fetches; a
circuit naming an unfiled LCSC id gets it filed once. `parts find <text>`
answers "we got anything that does this?" from the library before anyone
shops; when nothing matches it says where to look (pcbparts MCP, then
`parts get`). `parts export NE556DR --for diptrace` writes the .elixml, `--for altium`
an .IntLib with its STEP, `--for kicad` a .kicad_sym, a .pretty and a .3dshapes (9/5), all from the filed part.json — so
a symbol you replace by hand (a multi-part op amp) exports the same way a
JLC one does.

Filed 2026-08-27: the Atari Intercom and hall-sensor parts. Hall board
load went 3 s -> 0.14 s, Atari 20 s -> 0.5 s.

## The KiCad main library (9/5)

`~/tools/library/kicad/` is one `GS.kicad_sym`, `GS.pretty/` and
`GS.3dshapes/` (GS: Gentle Suggestions, the shop; Lunch is what gets
designed with it). Every `parts get` adds its part; `parts library add`
adds one by hand; nothing rewrites a part already there, and `parts
library rebuild` is the one deliberate exception. A footprint name two
parts share (every 0603 resistor is R0603) is filed once, from the first
part; a second part whose drawing differs under the same name is
reported and kept out. `parts library register` puts the GS row in
KiCad's global tables with a `GS_LIB` path variable (KiCad closed; a
version with no tables gets KiCad's template first). `sch build --for
kicad` writes a project's subset beside the sheet under the same
nickname, so `GS:<footprint>` resolves from the project folder when
there is one and from here when there is not. The .kicad_sym and .pretty
are in git; the STEPs are not, `rebuild` brings them back.

Read it with `parts`. Join it to a board with `netlist-resolve`. Fill it
with the `board-review` skill, or by hand — it is markdown on purpose, so a
wrong entry is spottable without running anything.

## pins.md

```markdown
# LM5106MMX/NOPB — 100 V half-bridge gate driver, programmable dead-time

- datasheet: datasheet.pdf — TI SNVS424D, revised December 2014
- package: VSSOP-10 (DGS)
- supply pin: 1 (VDD)
- extracted: 2026-08-04

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VDD | power_in | in | 14 V abs max | gate drive supply | §6.1 p.4 |
| 8 | IN | logic_in | in | -0.3 to VDD+0.3 | 200 kΩ internal pulldown | §6.5 p.5 |
| 10 | LO | logic_out | out | 0 to VDD | push-pull, 1.8 A sink | §6.5 p.5 |
```

**Outputs state what they swing to. Inputs state what they survive.** Those
two fields on one net are the entire check; everything else is supporting
cast. Limits may be symbolic — `VDD+0.3`, `VS+0.3` — and resolve against the
rail the supply pin actually sits on. Every ALL-CAPS word in the limit cell
is taken as a rail symbol, so `40 V abs max reverse (VRRM)` never resolves:
numbers and rail names in the limit, the datasheet's symbol names in Notes.

`Pin` accepts `7`, `7,8`, `5-8`, and `*`. A `*` row governs every pin the
table does not list, which is how a 100-pin MCU gets one abs-max row instead
of a hundred.

## The golden bond

A component is EasyEDA's data package: one symbol, one footprint, one
3D model, filed together as part.json. That bond is NEVER broken — no
symbol on another part's footprint, no footprint under another part's
symbol, no hand-grafted pattern on a board (Chris, 8/30: "illegal").
A wrong part is replaced whole, through `parts get` and the exporters.

## Type — closed set

    power_in  power_out  ground
    logic_in  logic_out  logic_od  logic_io
    analog_in  analog_out
    passive  nc

`logic_od` is open-drain, and the distinction decides cases: an open-drain
output on a net with a higher-voltage part is usually fine, a push-pull one
usually is not.

## Why every row cites a section and page

A poisoned entry is worse than no entry — it becomes a confident fact that
propagates into every future board and never gets re-questioned. A citation
makes a wrong row checkable in ten seconds. `parts --check` reports any row
without one, and any type outside the set above. Where part.json is filed
too it holds pins.md against the symbol: a pin the symbol lacks, a symbol pin
with no row and no `*` row, a package family that differs (9/4). The
datasheet line names the PDF in the part's folder, and that file is what a
cite is checked against. Write the sheet's revision on the line if it prints
one; many don't, and a missing revision is not a problem (11/5).

Pin numbering differs between packages of the same part. Never copy a pinout
from a part family; read the package you have.
