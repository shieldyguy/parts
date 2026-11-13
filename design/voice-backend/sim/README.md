# Simulation

`verify.py` simulates the design as drawn: `tools/net2spice.py` asks `kicad-cli` for the
netlist of `voice-backend.kicad_sch` and turns every part into a SPICE element by its MPN.
Nothing is typed in twice, so a wiring or value change in the schematic changes the result.

- `models.lib`: the LM13700 half (transistor level, from `parts/LM13700MX_NOPB/spice`, with
  an area parameter added to inject input-pair offset), 2N3904/3906, 1N4148, and a
  TLV9002-like op-amp (1 MHz, second pole at 4 MHz, rail clamps).
- `vb.py`: runs ngspice, reads the raw file, fits harmonics (frequency from zero crossings,
  least-squares fit of nine harmonics).
- `verify.py`: calibration as on the bench, cutoff sweep with THD, temperature, tolerances,
  feedthrough, VCA distortion and DIRT, supply current. Writes `results.md`.
- `voice-backend.net`: the netlist the last run used.

What is not in the simulation: the power sheet (ideal +5 V / −5 V sources stand in for it),
op-amp supply current (added by hand in the supply table), noise, and layout parasitics
beyond 8 pF on each OTA input and 5 pF on each OTA output.

Needs `ngspice`, `kicad-cli` (KiCad 9) and `numpy`.
