# Simulation

`verify.py` simulates the circuit file `../docs/voice-backend.txt`. `ckt.py` reads its
`part` and `net` lines and turns every part into a SPICE element by its MPN, so a value or
wiring change in the circuit file changes the result. The only source is the cell on J1.

This is a stand-in for the house `sim` tool, which could not run in the session that made
it (it needs `sch`, which needs packages from the `lcsc2altium` repository). The bench
belongs in `docs/sim.txt` once that runs.

- `ckt.py`: circuit file to ngspice deck. Pots are two resistors set by a travel fraction.
- `bench.py`: operating point, and the self-oscillation run with harmonic analysis.
- `vb.py`: raw-file reader; harmonics by zero-crossing frequency and a least-squares fit.
- `models.lib`: the LM13700 half (transistor level, from `parts/LM13700MX_NOPB/spice`, with
  an area parameter added to inject input offset), 2N3904/3906, 1N4148, BAT54, a
  TLV9002-like op amp (1 MHz, second pole at 4 MHz, rail clamps), a simple AO3401A, and
  the CJ431 as a 2.5 V source behind 0.2 ohm.
- `verify.py`: rails and current, range and self-oscillation, cell voltage, temperature,
  tolerances, feedthrough, VCA distortion and DIRT. Writes `results.md` and `../doc/`.

Not in the simulation: op-amp supply current (added by hand in the current table), noise,
and layout parasitics beyond 5 pF on each OTA pin.

Needs `ngspice`, `numpy` and `matplotlib`.
