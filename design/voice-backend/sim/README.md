# Simulation

`verify.py` simulates the design as drawn: `tools/net2spice.py` asks `kicad-cli` for the
netlist of `voice-backend.kicad_sch` and turns every part into a SPICE element by its MPN.
Nothing is typed in twice, so a wiring or value change in the schematic changes the result.
The regulator is in the deck too: the only source is the cell on J1.

- `models.lib`: the LM13700 half (transistor level, from `parts/LM13700MX_NOPB/spice`, with
  an area parameter added to inject input-pair offset), 2N3904/3906, 1N4148, a TLV9002-like
  op-amp (1 MHz, second pole at 4 MHz, rail clamps), a simple AO3401A.
- `vb.py`: runs ngspice, reads the raw file, fits harmonics (frequency from zero crossings,
  least-squares fit of nine harmonics).
- `verify.py`: operating point from the cell, calibration as on the bench, cutoff sweep
  with THD, cell-voltage sweep, temperature, tolerances, feedthrough, VCA distortion and
  DIRT, cell current. Writes `results.md` and the figures in `../doc/`.
- `t_reg.py`: the regulator alone (start-up, line and load steps).
- `voice-backend.net`: the netlist the last run used.

What is not in the simulation: op-amp supply current (added by hand in the current table),
noise, and layout parasitics beyond 8 pF on each OTA input and 5 pF on each OTA output.

Needs `ngspice`, `kicad-cli` (KiCad 9), `numpy` and `matplotlib`.
