# rdco: adversarial review of the netlist, 2026-11-15 (Opus)

## For Chris

1. **Should the board ever be off?** With a cell in J4 the boost runs all the time (compose.py
   ties nSHDN to BAT and drops pins_dsp's BOOST_EN on PC13). There is no switch, so the board
   draws about 0.2 A from the cell until the cell's own protection cuts it. Do you want it always
   on, a slide switch in BAT, or soft power (the `softpower-fet` block)? Your answer decides how
   finding 1 gets fixed.
2. **The cell.** The charger block takes for granted a *protected* pouch on a JST-PH, with
   pin 1 +. Will every cell have a protection board? What capacity is it? The capacity sets the
   charge current in finding 6.
3. **The dock's 5 V and the cell.** Today only USB VBUS charges the cell (U77.VCC is on VBUS, not
   +5V). On cell power, the boost also feeds J3.1, so it powers a buoy chain or an unpowered dock
   (+5V goes straight to J3, as on the dsp-g474). Is that what you want on both counts?

## Scope and verdict

I reviewed `docs/rdco.txt` (635 part lines, 519 placements, 381 nets, 59 BOM lines) as composed
by `compose.py`. The parts I checked were the dsp-g474 base (unchanged apart from the title, the
plan and the power line, checked by diff), eight voices, four RES blocks, REF/VTOP, LVL2,
HMF/HMQ/HML, MLP/MBP/MRST, XTAL, MIX, CHG, BOOST and PWR, and the MCU pin lines. There is no board
yet, so I did review items 1 and the netlist half of 2 only. I did not repeat the 10/7 review.
Ruled and not reopened: the LM13700 at 3.3 V (legs BRIEF, Chris 9/19), and the brief's State and
Open items.

**Verdict: not ready for a board.** Two findings block it, and both are cheap to fix. The boost
probably never starts from the cell (finding 1). The mid-rail reference drives about 8000 times
the capacitance its block allows (finding 2). Four more findings are datasheet violations or
missing protection, each a part or a value away from fixed.

What holds, checked against each maker's own drawing:
- **TMUX1308 (TI SCDS426E, Table 6-1, p.4).** 1 S4, 2 S6, 3 D, 4 S7, 5 S5, 6 EN# (active low:
  low connects the channel A2:A0 picks, high opens all), 7 N.C. (not connected inside), 8 GND,
  9 A2, 10 A1, 11 A0, 12 S3, 13 S0, 14 S1, 15 S2, 16 VDD. compose.py's hold mux lines match: S0..S7
  on 13 14 15 12 1 5 2 4, A0/A1/A2 on 11/10/9, CV_STROBE on pin 6, pin 7 left open. Moving pin 6
  to CV_STROBE is correct. Pin 7 is unconnected either way. The firmware's TIM20 setup (OC2M=7,
  PWM mode 2, CCR2 = 1.5 us) holds EN# low for the first 1.5 us of each slot, then moves the
  address and DAC after the strobe closes, which agrees with "while CV_STROBE is low".
- **74LVC1G3157GW (Nexperia rev 11, Table 3 and Table 4, p.3).** 1 Y1, 2 GND, 3 Y0, 4 Z, 5 VCC,
  6 S. S low selects Y0. Every voice has idle on Y0 (LEVEL2/VREF/LEVEL/VREF) and the RESET path on
  Y1 (BP/S1/LP/S2). This is right, and matches the sim's SW3157.
- **TLV9064 D package (SBOS839, pin diagram).** 1 OUT1, 2 IN1-, 3 IN1+, 4 V+, 5 IN2+, 6 IN2-,
  7 OUT2, 8 OUT3, 9 IN3-, 10 IN3+, 11 V-, 12 IN4+, 13 IN4-, 14 OUT4. Every voice's units match.
- **TLV9002 DDF package (SBOS833R, Fig 6-6).** 1/2/3 OUT1/IN1-/IN1+, 4 V-, 5/6/7 IN2+/IN2-/OUT2,
  8 V+. U9/U11/U12-type holds, the expo, REF/VTOP (U73) and MIX (U82: L on 2/3/1, R on 6/5/7)
  all match.
- **LM13700 (SNOSBW2F, pin table).** 1/16 ABC, 2/15 diode bias, 3/14 +in, 4/13 -in, 5/12 out,
  6 V-, 7/10 buffer in, 8/9 buffer out, 11 V+. Voice U5A (12-16) and U5B (1-5), and RES U69A/B,
  match the sim's OTA13700D (ABC INP INN OUT) node for node. The diode-bias pins are left open:
  the datasheet characterises the part with "pins 2 and 15 open". The buffers are parked with the
  base at VREF and the output 1M to VREF, so they are off, which is fine.
- **BC856B (hongjiacheng sheet, Function Diagram).** 1 B, 2 E, 3 C, matching Q2's QB/QE/IQ.
  **DMMT3906W (Diodes, SOT363 pin-out).** 1 B2, 2 B1, 3 C1, 4 E1, 5 E2, 6 C2, matching Q1A
  (B1 VREF, C1 RCA, E1 EM) and Q1B (E2 EM, C2 ABC, B2 VB2).
- **X322516MLB4SI (YXC sheet).** 1 OSC1, 3 OSC2, 2 and 4 the lid to GND, as wired. CL is 9 pF;
  12 pF + 12 pF with 2-5 pF of stray gives 8-11 pF, a few ppm off, against a cent of 578 ppm.
  gm_crit = 4 x 50 ohm x (2 pi 16 MHz)^2 x (12 pF)^2 = 0.29 mA/V. Fine.
- **NAU88C22 (datasheet rev 0.6, pin table).** 3 LLIN/GPIO2 and 6 RLIN/GPIO3 are line inputs.
  RLIN is GPIO3 only in 4-wire mode, and the base grounds MODE (2-wire). Register settings are in
  finding 13.
- **TP4056 ESOP8.** 1 TEMP (to GND: no thermistor), 2 PROG, 3 GND, 4 VCC, 5 BAT, 6 STDBY# (open),
  7 CHRG# (to the LED), 8 CE (to VCC), 9 EP (to GND). These match the block. **AP3012** (BCD rev
  1.6): 1 SW, 2 GND, 3 FB, 4 SHDN, 5 VIN. FB is 1.25 V, so 51k over 20k gives 4.44 V nominal.
- **MCU.** `pins_dsp.py --check` passes: every function is on a pin that has it, no pin is used
  twice, and none sits on a dsp-g474 pin. The G473 has TIM20, TIM5, DAC3/DAC4, OPAMP4 and COMP4
  (DS12712 features list; PB12 OPAMP4_VOUT and PB0 COMP4_INP are on the LQFP-64 pin table).
  PF0/PF1 (5/6) were free on the base.
- **Netlist hygiene** (my own parse, plus `sch check` of the staged sheet against the circuit).
  No pin is on two nets, no net has one pin, and no part is unconnected. Every cross-block net is
  one of the intended ones (BPn, LPn, CVxn, IQn, RESn, RESETn, LEVEL2, VTOP, CV_*, MEAS_*).
- **Power path.** USB alone works: VBUS -> D1 -> +5V about 4.7 V -> LDL1117, and U77 charges from
  VBUS. The dock alone works (+5V = 5 V, and D5 blocks the boost). Cell plus USB works: VBOOST
  4.44 V - D5 = about 4.1 V, which is under USB's 4.7 V, so USB carries the load and the boost
  idles at ICC 2.5 mA (AP3012 p.6). With no cell, U77's BAT saws 4.05-4.2 V into the boost's
  VIN, which idles. That is harmless. **Cell alone does not work: see finding 1.**
- **Headroom on cell power.** At 3.0 V the boost needs about 0.19 A in for about 0.11 A at
  4.44 V. The peak inductor current is about 0.28 A, against the 500 mA switch limit and L1's
  920 mA saturation. D5 drops about 0.35 V, so +5V is about 4.1 V. The LDL1117's dropout is
  600 mV max at 1.2 A, about 75 mV at 0.15 A, so it holds 3.3 V with about 0.6 V to spare.
- **+3V3 load, worst case, nominal parts.** TLV9064 32 ch x 0.54 mA = 17 mA (24 mA at max).
  LM13700 x 12: about 18 mA with every voice at the 850 uA ceiling, plus 3 mA for the resonance
  OTAs. Expo/ABC current 7 mA. TLV9002 36 ch x 60 uA = 2 mA. MCU at 160 MHz with DACs, OPAMP4,
  COMPs and HSE about 45 mA. Codec about 10 mA. LED 1.3 mA. Total **about 105 mA worst, 80 mA
  typical**. The LDL1117 then dissipates 0.2 W on USB.

## Findings, worst first

### 1. BLOCKING: the boost is not guaranteed to start from the cell (U78.4 nSHDN, R219 100k to BAT)
- **What.** compose.py moves R219, the block's 100k pull-down, from GND to BAT, so it becomes a
  pull-up. The AP3012's SHDN pin draws **55 uA at 3 V** ("SHDN Pin Bias Current", Electrical
  Characteristics p.6, VSHDN = 3 V; Figure 5 shows it rising with the pin voltage). The datasheet
  needs **1.5 V min** for ON (VTH, p.6; pin table: "Connect to 1.5V or higher to enable").
- **Evidence.** 55 uA through 100k drops 5.5 V. If the pin behaves like the roughly 55 kΩ it
  shows at 3 V, it sits at about 0.35 x BAT: 1.05 V at a 3.0 V cell, 1.30 V at 3.7 V, 1.47 V at
  4.2 V. All of those are below VTH.
- **Consequence.** On the cell alone, +5V never comes up and the board is dead.
- **Fix.** Tie nSHDN straight to BAT (the pin is rated 16 V) and delete R219. That also drops a
  part. Or use 10k or less, or a switch (For Chris 1).

### 2. BLOCKING until fixed or simulated: VREF's follower drives about 8-16 uF directly (U73A.1, net VREF)
- **What.** Every voice's idle reservoirs hang on VREF. C22-type parts (BP, 1 uF) sit through
  U8.3/U8.4 in series with LEVEL2's 10 uF. C23-type parts (LP, 1 uF) sit through U10 in series
  with each voice's LEVEL (1 uF C33-type plus 47 Ω to the TLV9002). Each branch has only two
  switch resistances in it (about 13 Ω).
- **Evidence.** I worked out the impedance of that network (scratch `vref_pm.py`). VREF sees
  **15.9 uF at 100 Hz, 8.7 uF at 10 kHz, with under 1 Ω of resistance above 10 kHz**. The block's
  own flag says "VCC/2 from the op amp's output; **no more than 1 nF on it**", and its plan says
  "a block that decouples VREF harder puts its own resistor in front of the capacitor". TLV9002
  pins.md (SBOS833R Fig 7-24 to 7-26): the overshoot and phase-margin curves stop at 1 nF.
  bench33.cir models VREF as an ideal source with 1 Ω and 1 uF (`VR`/`RVR`/`CVR`), so the follower
  was never simulated against this load.
- **Consequence.** The phase margin of the reference for all 16 integrators, 24 OTA inputs, the
  expo and the mixer is unknown and likely poor. A ringing VREF lands in every voice at once.
- **Fix.** Do what the block says: put 22-47 Ω from U73A.1 to the VREF net, with a 10 uF bulk on
  VREF (a value already on the board). My single-pole check gives a phase margin above 80° with
  22 Ω and 10 uF, but treat that as a sketch. Simulate U73A with TI's TLV9002 model on the real
  load before the board. Finding 16 would also halve this load.

### 3. Should-fix: the buffered DAC outputs drive 33 nF holds, against a 50 pF limit (U1.18 PA4, U1.19 PA5, U1.20 PA6 -> U79/U80/U81 pin 3)
- **What.** Each DAC pin carries TMUX1308 CDON, 40 pF at 3.3 V (SCDS426E §7.6), plus the pin.
  For 1.5 us of every 5 us slot it also carries a 33 nF C0G behind RON, which is **120 Ω typ,
  330 max, 370 max at 85 °C at 3.3 V** (§7.6; the pins.md row quotes the 5 V figures).
- **Evidence.** STM32G473 DS12712 Table 72: with the DAC output buffer ON, **CL ≤ 50 pF** and
  RL ≥ 5 kΩ. With the buffer OFF, RO is 9.6-13.8 kΩ. hold.cir drives the hold through an ideal
  source with 10 Ω and no current limit, so the DAC's own limits were never in the evidence.
- **Consequence.** Whether the DAC buffer is stable with 33 nF behind 120-370 Ω is not
  specified. A note change asks for ΔV/120 Ω, up to about 20 mA, and the buffer will slew-limit
  it, so CV moves slower than simulated. The buffer-OFF mode (11.7 kΩ) would give an effective
  time constant of about 10 ms with this strobe ratio (390 us x 40/1.5).
- **Fix.** Bench one DAC, one TMUX1308 and a 33 nF before the board is laid out. If it misbehaves,
  put a TLV9064 section per DAC as the buffer (the part is built to drive capacitance), or use a
  smaller hold capacitor with the charge-injection arithmetic redone (TMUX QINJ is about 1 pC).

### 4. Should-fix: OPAMP4 drives 22 Ω into about 18 uF (U1.34 PB12 -> R222 -> C163 and eight reservoirs)
- **Evidence.** DS12712 Table 78: **CLOAD ≤ 50 pF, RLOAD ≥ 4 kΩ, ILOAD ≤ 500 uA**. At power-up
  the load asks for 1.65 V / 22 Ω = 75 mA. bench33 models LEVEL2 as an ideal source with 22 Ω and
  1 uF.
- **Consequence.** Stability is unspecified, and the startup slew is limited to about
  0.5 mA / 18 uF = 28 V/s.
- **Fix.** Raise R222 to at least 3.3 kΩ so the op amp never sources more than 0.5 mA. C163 still
  makes LEVEL2 stiff for the reservoirs' tiny recharge. Better still, see finding 16: the
  firmware holds LEVEL2 at a constant VREF.

### 5. Should-fix: no reverse-polarity protection on the cell (J4 -> BAT: U78.5, U77.5, L1, R233)
- **What.** `powerin-lipo-pfet` is in the brief's paste list but compose.py never pastes it. The
  charger block's own plan says "Pin 1 of the PH is +; LiPo makers disagree, so check the cell."
- **Consequence.** A reversed cell puts -3.7 V on the AP3012's VIN and the TP4056's BAT. Their
  substrate diodes then carry the cell's short-circuit current until its protection trips, if it
  has any. Both chips are lost.
- **Fix.** Paste powerin-lipo-pfet (AO3401A, gate to GND) between J4.1 and BAT. Its bulk at the
  leads can stand in for C158. That is the size of the real threat.

### 6. Should-fix: charging plus the board overdraws a default USB port (R215 2.4k)
- **Evidence.** The TP4056 sheet gives 500 mA for 2.2k (p.3), so 2.4k is about 460 mA. U77 takes
  that from VBUS beside the board's 80-105 mA through D1, about 0.55-0.6 A in total. J1 is an
  Rd-only sink (R3/R4 5.1k), so it may draw the Default USB Power of 500 mA. The block's plan
  ("inside what a bare USB 2.0 port promises with a board drawing beside it") does not hold for
  this board's load.
- **Fix.** Use 3.9k (already on the BOM, x8) for about 280 mA, or about 390 mA in total. It
  drops the 2.4k line. Charge time depends on cell capacity (For Chris 2).

### 7. Should-fix: 10/7 finding 7's condition is now met: the DACs are the CV and sit on the digital rail (U1.28/29, C6; R213; R220)
- **What.** 10/7 said VDDA/VREF+ sharing one 1 uF with no 100 nF "matters if the G474's ADC or
  DAC is ever used for CV". The DACs now set every voice's frequency, resonance and level.
  VREF+ = VDDA = the MCU's +3V3. VREF follows +3V3/2 through a 3.2 Hz filter (C152), but the DAC
  outputs follow +3V3 instantly. Above 3 Hz, rail noise therefore shows up in CV - VREF as an
  error that does not scale away with the rail.
- **Evidence.** 291 codes an octave, so 1 mV is 1.2 codes, about 5 cents of resonator tuning.
  bench33 runs `rip=0`, and its comment says "the board has 47 uF there" behind 1 Ω. No such
  filter exists in the circuit: the voices take +3V3 straight.
- **Fix.** Make one analog node behind 1-10 Ω plus bulk. It feeds VDDA/VREF+ (28/29), the REF
  and VTOP dividers (R213, R220) and the voices' supplies. Then everything that sets CV moves
  together. At the least, give C6 its 100 nF and run bench33 with realistic `rip`.

### 8. Note: Q2's resonance current tops out near 75 uA, not 145 uA (all voices: Q2.3 -> IQn)
- **Evidence.** Q2's collector goes to the LM13700's ABC pin, "2 diode drops above the negative
  supply" (SNOSBW2F §8.2, about 1.2 V). Q2 saturates once its emitter (= CVQ) drops below about
  1.4 V, so Iq ≤ (2.91 - 1.4)/20k ≈ 75 uA.
- **Consequence.** The flag "0 to 145 uA" is wrong. bench33's cvq = 1.795 V (55 uA) is inside the
  working range.
- **Fix.** Firmware clamps CVQ at 1.5 V or above. Correct the flag in rdco-voice.txt.

### 9. Note: at worst-case tolerance the boost can share the load while USB is in (R217/R218, D5)
- **Evidence.** VFB is 1.17-1.33 V (p.6), so VBOOST is 4.15-4.72 V and, after D5 (0.3-0.45 V),
  3.7-4.4 V. The USB path is 4.75-5.25 V minus D1, so 4.3-4.95 V. At the corners the cell carries
  part of the load while U77 charges it, and U77 may never see its C/10 termination.
- **Consequence.** Harmless, typical values are fine, and D5 earns its place (it is what keeps USB
  in front). Do not drop D5 for economy without lowering the setpoint.

### 10. Note: the RES inputs take BPn after the voice's 1k (R181.1 etc. on BP1..8)
compose.py wires RES `BPA='BP%d'` to the voice's BP_OUT, which is behind R26 1k. The sim's R8
takes `bp` directly, so the resonance gain is 22.39k/23.39k, 4.3 % below what was simulated.
The servo absorbs it. Either take the voice's own BP (V1_BP) or know that the slope moved.

### 11. Note: the resonance hold's input crosses the TLV9064's input transition (U6C.10-type, CVQ)
SBOS839 specifies CMRR to (V+) - 1.4 V, which is 1.9 V here. CVQ works from 1.8 V to 2.9 V, so
it crosses that point, and models.lib line 14 leaves it out. The offset step there goes into the
servo's trim, but no simulation has checked it.

### 12. Note: the sim and the circuit disagree on the hold op amps
channel33.inc uses TLV9064 for all three holds (XHF/XHQ/XHL). The circuit uses TLV9002 for
CVF and CVL (U9A/U9B-type), which has 1200 Ω open-loop output impedance against 100 Ω, and
1 MHz against 10 MHz. The LEVEL node's recharge after a reset is what changes. Rerun requirement 2
with the TLV9002, or fit the spare TLV9064 sections.

### 13. Note (firmware): what the new parts ask of the code
- **Codec LLIN/RLIN.** R2 must have BSTENL/BSTENR on, since the boost mixer must be powered for
  any LIN path. R47[6:4] / R48[6:4] (LPGABSTGAIN/RPGABSTGAIN, default 000 = disconnected) set the
  gain. Leave R44 LLINLPGA/RLINRPGA at 0. Full scale is 1.0 Vrms at 0 dB. Four voices in phase
  give 4 x 0.8 V x 22/47 = 1.5 V peak (1.06 Vrms), so use -3 dB or less. The dock's AUX inputs sum
  in the same boost stage.
- **11/13 firmware (`mcu/rdco_g474.c`).** It enables VREFBUF at 2.048 V (line 450), but VREF+ is
  now tied to +3V3, so that call must go. It also DMAs CV_A to GPIOC (old PC10-12), and the address
  now sits on PA8-10.
- **Boot states.** At reset, PA15 (JTDI) and PB4 (NJTRST) have pull-ups, so voices 5 and 7 sit in
  reset through boot. The other voice pins, CV_STROBE, CV_A* and MEAS_A* float into CMOS inputs
  (TMUX1308 pins.md: "never floating"). None of this harms anything. A single 100k pull-up on
  CV_STROBE would keep the holds open through boot, if wanted.

### 14. Note: the VBUS capacitance is above the USB attach limit (C157)
C157 (10 uF) now sits directly on VBUS, and C7 (10 uF) plus the LDO's load sit behind D1. That is
more than the 10 uF a USB 2.0 device may present at attach. Many products ship like this, and this
board's risk is low.

### 15. Economy: BOM lines a value on the board already covers (59 lines today)
- C159 (C19666, 4.7 uF 16 V) and C161 (C29823, 4.7 uF 50 V 1206): use C19702 10 uF (x16 on the
  board). At 4.44 V an X5R 10 V 0603 keeps roughly half, which is still at least 4.7 uF. Saves
  2 lines.
- C160 22 pF across R217: use C1658 30 pF (x8). The zero moves from 142 to 104 kHz. Saves 1 line.
- R220 2.7k / R221 20k: use 3.9k / 30k (both x8). VTOP becomes 2.920 V instead of 2.907 V. Saves
  1 line.
- R215: 3.9k (finding 6). Saves 1 line. R219: delete (finding 1).
- R222 22 Ω: 47 Ω (x8) if a small resistor stays. If finding 4's fix is taken, the value changes
  anyway.

### 16. Economy, worth simulating: reset BP with one switch across C1
The firmware holds LEVEL2 at DAC_CENTRE (rdco_g474.c:322; bench33 `level2=1.65`), so BP always
resets to VREF, which means 0 V across C1. One 74LVC1G3157 (Z on S1, Y1 on BP) shorting C1 for
the pulse does that. It makes the op amp a follower, not the inverting amplifier the brief found
overloads, and in the synced sine nothing moves. It would remove U5 and C5 from each voice and U4
becomes the shorting switch: 16 parts. It also removes DAC4, OPAMP4, R222, C163 and PB12
(findings 4 and 15), and the LEVEL2 half of finding 2's load. Run it through req2 and req1 before
taking it.

### 17. Note: parts and pins
- Q2 BC856B is hongjiacheng C20069136, an extended part with no datasheet URL in part.json. I
  could not check JLC stock (no pcbparts MCP here). A mainstream BC856B may be a basic part.
- pins_dsp.py counts BOOST_EN (PC13) and MUTE (PC4), "47 of 52". compose.py wires neither, so
  45 pins are used and seven are free. BOOST_EN lives on only as the name of the U78.4/R219 net.
- R219's line and the 10/7 comment still describe the block's purpose ("nSHDN held low through
  reset"). It now pulls up.

## ERC: `sch check` of the staged sheet against the circuit
- **Real: 0.** No net mismatches against the circuit file, no part number or value conflicts.
- **Drawing (the drafter's, the sheet is mid-rebuild): 38 overlaps** (LED_RUN and +3V3 wires
  through the MCU's new port labels) and **63 vocab** (room, clear, template).
- **Noise: 4 header warnings.** CN2 and J3 keep the pinouts their cables fix.

## Coverage, and what I could not check
- The board-review skill's pass 1, one agent per net, was **not run**: 381 nets. Instead I made
  one scripted pass over every net (pins on two nets, single-pin nets, cross-block nets) and
  checked every added net class by hand against the datasheets named above. Pass 2 by subsection
  is the findings above.
- **Not confirmed against makers' documents.** AN2606 (no web check): PA9/PA10 (USART1) and
  PB12-PB15 (SPI2) are ROM bootloader pins now on voice nets, and PB12 is held low by C163 at
  boot. Check that none of this can capture the ROM ahead of USB DFU. Also TI's TLV9002 model
  (none in the library), for finding 2. Also the DAC buffer's real behaviour into 33 nF
  (finding 3), which needs a bench. Also JLC stock for all parts.
- **No simulation run.** Finding 2's phase numbers come from a single-pole hand model in scratch,
  not from ngspice.
