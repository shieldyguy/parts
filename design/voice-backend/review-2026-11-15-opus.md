# Review: voice back end, 2026-11-15 (Opus)

Adversarial review of the signed sheet (`kicad/voice-backend.kicad_sch`, circuit file
`docs/voice-backend.txt`) before any block is placed. There is no board, so step 2's board half
(netlist against copper, sides) and step 3 (copper) were skipped. Steps 1, 2's schematic half
(sheet against circuit file, footprints against makers), 4 (from the BOM) and 5 (ERC) were done.
Two ngspice runs on the design's own bench models (`sim/ckt.py` decks, scratch only): operating
points at the corners, and VCA distortion at the levels the circuit really produces.

## For Chris

1. **What VCA control feedthrough is acceptable?** On paper the null is perfect (0.01 mV), but
   that comes from the model. TI's LM13700 sheet gives an input offset change of 0.1 mV typ and
   3 mV max over IABC 5 to 500 uA (Electrical Characteristics, p.5). The OTA sees only 3.5 to
   4 mV of signal, so a full VCA_CV step should leave about 2.7 mV typ at VCA_DC, and up to
   about 80 mV, against about 110 mV peak of signal. Trimming at one CV cannot remove that. Is
   -30 dB typ acceptable, or should the VCA take a larger input signal (which costs THD, see F1)?
2. **What level should VCA_OUT deliver?** At full CV it gives 220 mV p-p for 1.2 V p-p in
   (-15 dB). The fix in F1 lowers that by another 3 to 6 dB.
3. **The header has no supply pin.** The controller is powered on its own and shares only
   J2.1 GND, with the audio and CV returns all on that one pin. Is that intended?

## Verdict

**Ready to place; not ready to order** until F1 and F2 are fixed. Both fixes change one
resistor value each, with the same footprint and the same block. The sheet matches the circuit
file exactly (51 of 51 multi-pin nets, compared pin by pin). Every roled pin I checked matches
its maker's drawing, and nothing is driven past an absolute maximum.

## Blocking (before fab)

**F1. The VCA misses 0.1 % THD at the levels this circuit gives it.** The VCA at 0.06 % was
measured only with a 0.6 V pk source in place of LP. HD3 grows with the square of the amplitude.
- LP's passband gain is 2.13: the input divider R14/R15 (1:23) against the LP feedback R18 into
  R16‖R17 (1:49). So the flagged AUDIO_IN of "about 1 Vpp" gives 1.07 V pk at LP.
- Self-oscillation gives 0.87 V pk at 27 C and 0.94 V pk at 0 C at the top of the range
  (`sim/results.md` §2, §4).
- Simulated (run 2, nulled, CV 3.3 V): **0.118 %** at 0.87 V pk and 27 C; **0.165 %** at
  0.94 V pk and 0 C. Scaling the measured 0.057 % / 0.069 % gives 0.18 % / 0.22 % at 1.07 V pk.
- The spec holds only up to about 0.79 V pk at 27 C and 0.72 V pk at 0 C.
- Fix: R34 51k to **100k** (a value already on the board): divider 1:279, worst case about
  0.06 %. The cost is 5.8 dB of output level and SNR, and DIRT's maximum drive falls by the
  same ratio. R34 at 75k (also on the board) gives about 0.10 % at 0 C, which is marginal.

**F2. The CJ431 runs below its guaranteed minimum current from a 3.0 V cell.** U1 at R1 = 470 Ω:
- At a 3.0 V cell the sim gives **0.889 mA** cathode current (run 1, `@bu1[i]`). The REF loads
  take 0.175 mA: R2/R3, R29/R30, RV3, R50-RV1-R51 and R33.
- JCET's sheet (p.2) gives IKA(min) as 0.45 mA typ, **1.0 mA max**. Regulation stops being
  guaranteed below a 3.04 V cell, or 3.07 V with REF at 2.525 V and R1 at +1 %.
- The sim cannot show this: it models U1 as a 2.5 V source behind 0.2 Ω.
- Every frequency and level hangs from REF, so the "holds over 4.2-3.0 V" spec rests on it.
- Fix: R1 to **360 Ω** (R40's value). That gives 1.21 mA at 3.0 V (1.13 mA at worst
  tolerance) and adds 1.1 mA at 4.2 V. Worst-case cell current becomes about 9.4 mA, which is
  under 10 mA (see F4). 390 Ω (C23151, basic, filed) gives 1.11 / 1.03 mA and 9.1 mA if you
  want more current margin.

## Should fix

**F3. The NULL range is short on one side.** RV3 spans REF to GND into R38 100k / R35 470 Ω:
- That injects -7.8 to +3.9 mV at U5B pin 4, and the nominal null already uses +0.39 mV
  (30 % of travel).
- That leaves 3.5 mV on the short side against the 4 mV maximum Vos (TI p.5). The sim only
  nulled the long-side sign.
- Fix: R38 to 75k (R57's value): -10.4 to +5.2 mV. One percent of travel then moves the output
  step by 2.0 mV instead of 1.5 mV.

**F4. The README's current figures are wrong.** Run 1: pot at 100 % with CUTOFF_CV at 3.3 V:
- U9A sits at its rail (EXPO_SUM 0.094 V) and **Q6 saturates** (VEC 0.12 / 0.18 / 0.24 V at
  0 / 27 / 50 C). Q6 then carries **1.42 / 2.00 / 2.33 mA**, not the 1.5 mA in R58's comment;
  saturation sets that ceiling, not R58.
- Per bias pin that is 1.17 mA at most, under the 2 mA absolute maximum.
- Cell current at 4.2 V is 8.0 mA at 27 C and about 8.3 mA at 50 C, op amps included, not the
  README's "4.4 mA worst case". It is still under 10 mA. Correct the README and R58's comment.

**F5. The TLV9002 input stages change over inside the cell range.** TI §8.3.2 puts the input
transition between (V+) -1.4 V and (V+) -0.8 V:
- U9A/U9B (expo, VREF), U4 and U6B sit at 1.667 V, which is (V+) -1.33 V at 3.0 V: inside the
  band for some parts below a 3.07 V cell.
- U6A sits at 1.90 V, which is (V+) -1.10 V: inside the typical band at 2.9 to 3.1 V.
- The offset step is unspecified. Each 1 mV of shift moves the cutoff about 2.5 % (U9B) or
  3.3 % (U9A). The op-amp model has no input-stage changeover, so the 1.3 % figure over
  4.2-3.0 V does not cover this.
- Lowering VREF would trade it against Q6's headroom (F6). Bench: cutoff at 3.3 / 3.1 / 3.0 V.

**F6. Headroom on the LM13700 bias pins (your question).** The bias pins sit at 2 Vbe,
1.24 to 1.53 V in the model:
- Q6 at 20 kHz (pot 93 %) has VEC 0.33 / 0.22 / 0.42 V at 27 / 0 / 50 C. At 0 C its
  collector-base junction is forward-biased by 0.49 V, so the spare top octave compresses when
  cold.
- Q4 at full VCA_CV has VCE 0.17 V at 27 C and 0.075 V at 0 C, which is saturated: about 1 %
  gain loss. Low impact.
- These margins are independent of the cell. Note them for the bench.

**F7. The SVF's DC drift with cutoff, from the datasheet rather than the model.** The same
offset change (0.1 typ, 3 mV max) at OTA1, referred to LP through 1:49, moves LP DC by about
5 mV typ and up to 150 mV over a sweep, against the 11 mV simulated. That lands on LP_OUT
(DC-coupled) and as a thump through C12.

**F8. Fab economy.** Q4/Q6 are hongjiacheng C7420354 (extended). JLC's basic MMBT3906 is
CJ's C2940, from Q5's maker, not filed. Four extended resistor lines (130k, 360 Ω, 36k, 69.8k)
add loading fees; that is your call. LM13700, AO3401A, MMBT3906, 1N4148WS, 3362P, the header and
the PH connector have no pins.md envelope.

## Your other questions, answered

- **LM13700 at 3.0 V (ruled; what it costs).**
  - Inputs at 1.667 V sit 1.33 V below V+ and 1.67 V above V-. The datasheet's typical
    common-mode range is 1.5 V in from each rail (±13.5 V at ±15 V; 3 V min).
  - From the internal structure (§7.3.1): the tail needs about 2 Vbe + Vce(sat), roughly
    1.4 V, leaving about 0.25 V below the inputs (less when cold; DIRT's 100 mV pk eats half
    of it). The input pair's collectors sit at V+ -2 Vbe, about 1.75 V at 3.0 V, leaving about
    0.3 V before saturation.
  - Output: 1.33 V of headroom against 0.8 V typ needed. Fine.
  - Linearising diodes: their bias pins would sit about 2.3 V up, so ID fed from VCC would
    vary 2.6x over the cell range, and VCA gain with it. Leaving them out costs the
    feedthrough-to-signal ratio in For Chris 1 and the small OTA input levels.
- **CJ431 with 10 uF.** Stability: JCET publishes no stability chart (could not confirm).
  TI's TL431 boundary, a different die, puts µF-class loads with VKA = VREF in its stable
  region. CL10A106KP8NNNC at a 2.5 V bias is perhaps 5 to 7 µF. Look at REF on the bench.
  Current: see F2.
- **Q1, AO3401A.** Drain on the cell (J1.1), source on VCC, gate on GND. The body diode is
  anode-cell, so it is correct both ways round: Vgs = -3.0 V at a 3.0 V cell, against Vth
  -0.5 to -1.3 V and Rds(on) 85 mΩ max at -2.5 V, so the drop is under 1 mV. A reversed cell
  gives Vgs 0 with the body diode reversed. Vgs stays within its ±12 V maximum.
- **TLV9002 ranges, stage by stage.**
  - U4A/U4B outputs swing 0.73 to 2.61 V in oscillation. A 1 Vpp input gives LP 0.6 to
    2.74 V, so resonance peaking clips at a 3.0 V cell (R14 at 47k would halve LP gain).
  - U6B reaches 0.36 to 2.97 V with DIRT at 100 % at 3.0 V: it touches the rail.
  - U9A rails by design in the worst corner.
  - Common-mode: see F5. Nothing exceeds an absolute maximum. A 3.3 V CV with the cell low or
    absent puts at most 25 uA into a clamp, through R52.
- **Header.** J2 pins 1 GND, 2 AUDIO_IN, 3 CUTOFF_CV, 4 VCA_CV, 5 VCA_OUT, 6 LP_OUT, 7 BP_OUT
  match the nets and the flags.
- **Pins against the makers' drawings.**
  - Numbered by the maker and matching: CJ431 (1 REF, 2 K, 3 A; anode on GND),
    MMBT3904/MMBT3906 (1 B, 2 E, 3 C), the Alps RK09L (3 is the clockwise end, so CUTOFF, RES
    and DIRT all increase clockwise; law 1B), the header and J1.
  - Roles named by position only: AOS (G at the pin-1 dot, so 1 G, 2 S, 3 D: correct),
    1N4148WS (band only; D1/D2 are antiparallel, so either way round works), and JIERR's 3362P
    (ends symmetric, wiper by geometry; 5.0 / 2.5 mm pitch matches the footprint). None of them
    is blocking.
  - All footprints are JLC-filed, so none is hand-filed. SOT-23 pad chirality checked.

## ERC

Five `power_pin_not_driven` warnings, on power symbols with no PWR_FLAG: 0 real, 0 import
leftover, 5 noise.

## Could not check

- Live JLC stock (no pcbparts here).
- CJ431 stability (no maker chart).
- The real LM13700's headroom and the TLV9002's changeover offset at 3.0 V (generic models).
- Board steps 2b and 3 (no board).
- Earlier reviews: none beside the design.
