# The parts cache

One directory per manufacturer part number, exactly as it appears in the
netlist. Slashes and spaces become underscores in the directory name;
`pins.md` records the real one.

    LM5106MMX_NOPB/
        datasheet.pdf
        pins.md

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
rail the supply pin actually sits on.

`Pin` accepts `7`, `7,8`, `5-8`, and `*`. A `*` row governs every pin the
table does not list, which is how a 100-pin MCU gets one abs-max row instead
of a hundred.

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
without one, any part whose datasheet revision is unstated, and any type
outside the set above.

Pin numbering differs between packages of the same part. Never copy a pinout
from a part family; read the package you have.
