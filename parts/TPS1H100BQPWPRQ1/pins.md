# TPS1H100BQPWPRQ1 — TI 40 V, 100 mOhm single-channel smart high-side switch, current-sense version (B), HTSSOP-14 PowerPAD

- datasheet: datasheet.pdf — TI TPS1H100-Q1, SLVSCM2D (Rev. D), October 2014, revised December 2019
- package: PDSO-G14_L5.0-W4.4-P0.65-LS6.4-BL-EP — the filed name; TI's HTSSOP-14 (PWP) with exposed thermal pad, numbered 15 in the symbol
- supply pin: 8, 9, 10 (VS); ground 2 (GND)
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Version B has the analog current-sense output CS on pin 14 where version A has the open-drain
ST; the Pin Functions table (p.3) lists both columns. The filed symbol (part.json, LCSC C475505)
numbers 1 NC, 2 GND, 3 IN, 4 NC, 5-7 OUT, 8-10 VS, 11 NC, 12 DIAG_EN, 13 CL, 14 CS, 15 PAD, which
matches the version-B column pin for pin.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 8,9,10 | VS | power_in | in | -18 to 48 V abs max; 5 to 40 V operating | drain of the switch, battery side. 48 V holds for t < 400 ms only (load-dump note 4); -18 V reverse polarity for t < 60 s with the 1 kOhm-plus-diode GND network (note 5). Nominal operating current 5 mA max (IN high, no load), 10 mA max with a 10 Ohm load; standby 0.5 uA max at 25 C, 5 uA at 125 C with IN and DIAG_EN low; 1.2 mA max with DIAG_EN high and IN low. UVLO: restart 3.5-4.0 V rising, shutdown 3.0-3.5 V falling. Extended operation 3.5-5 V with RDS(on) up to 120 mOhm | §6.1 p.4 (abs max, notes 4-5); §6.3 p.4; §6.5 p.6 |
| 2 | GND | ground | - | 0 V reference; -50 to 20 mA abs max | reverse current on GND -50 mA continuous, -250 mA for t < 120 s. With a GND network the device GND sits about 0.6 V above board GND; CL's resistor must then return to device GND, and the pad goes to device GND through the network by one trace (§10.2.2 p.38) | §6.1 p.4; §7.3.4.9 p.29; §10.2 pp.37-38 |
| 3 | IN | logic_in | in | -0.3 to 7 V abs max; 0 to 5 V operating | VIH 2 V min, VIL 0.8 V max, 250 mV hysteresis; 500 kOhm internal pulldown, so an undriven IN holds the output off; pin current -30 to 2 mA abs max. TI asks a series resistor from the MCU, 4.7 kOhm at 3.3 V, 10 kOhm at 5 V (§7.3.4.10). PWM on IN 2 kHz max | §6.1 p.4; §6.5 p.6; §7.3.4.10 p.30 |
| 12 | DIAG_EN | logic_in | in | -0.3 to 7 V abs max; 0 to 5 V operating | same thresholds as IN; 150 kOhm internal pulldown. Low: CS is high impedance; with IN on, protection stays; with IN off, no diagnostics and 0.5 uA standby (Table 2) | §6.1 p.4; §6.5 p.6; Table 2 p.21 |
| 5,6,7 | OUT | power_out | out | VS-70 to VS; 4 A nominal | source of the NMOS switch, to the load. RDS(on) 80 mOhm typ / 100 mOhm max at 25 C, 166 mOhm max at TJ 150 C. Internal current limit 7-13 A; external limit set by CL. On inductive turn-off OUT is clamped at VS minus VDS clamp, 50-70 V. Single-pulse switch-off energy 70 mJ max at VS 13.5 V, L 8 mH, TJ 150 C (note 6); Figure 34 gives max current per inductance. Off-state leakage 0.5 uA max at 25 C, 3 uA at 125 C. Body diode VF 0.7 V typ at -0.2 A; reverse current with OUT above VS: 2 A for t < 60 s (Irev2). Turn-on/off delay 20-50 us, slew 0.1-0.5 V/us at VS 13.5 V | §6.1 p.4; §6.5 p.6; §6.7 p.9; §7.3.3 pp.19-21 |
| 13 | CL | analog_out | out | 0 to 1.233 V; -0.3 to 7 V abs max | sources IOUT/2000 into RCL to device GND; the loop regulates when it reaches VCL,th 1.233 V, so ILIM = 1.233 x 2000 / RCL. Limit accuracy ±20% at ILIM ≥ 0.5 A, ±14% at ≥ 1.6 A, for overloads above 1.5x the setting; TI recommends settings above 500 mA. Tie to GND for the internal limit alone. Pin current -2 to 30 mA abs max | §6.1 p.4; §6.5 p.7; §7.3.2 pp.18-19 |
| 14 | CS | analog_out | out | 0 to 4.9 V; -2.7 to 6.5 V abs max | sources IOUT/500 into RCS: VCS = IOUT x RCS / 500, linear 0-4 V for IOUT 0-4 A at VS ≥ 5 V. Accuracy ±3% at ≥ 1 A, ±5% at ≥ 0.1 A, ±7% at ≥ 50 mA, ±10% at ≥ 25 mA, ±80% at ≥ 5 mA. Faults (current limit, thermal shutdown or swing, off-state open load or short to battery) pull CS to VCS,H 4.3-4.9 V at VS ≥ 7 V, min(VS-0.8, 4.3) at VS ≥ 5 V, with at least 10 mA of drive. On-state open load or short to battery reads near 0. High impedance with DIAG_EN low, 1 uA leakage. Settles in 150 us after IN rises, 10 us after DIAG_EN changes | §6.1 p.4; §6.5 p.7; §6.6 p.8; §7.3.1 pp.16-17; Table 1 p.21 |
| 1,4,11 | NC | nc | - | - | no connection; TI recommends leaving them floating, or to device GND | p.3 Pin Functions; §7.3.4.9 p.29 |
| 15 | PAD | passive | - | - | thermal pad. To board GND copper without a GND network (§10.2.1); through the network by one trace with it (§10.2.2); or floating. RθJA 41 C/W on JEDEC 2s2p | p.3 Pin Functions; §6.4 p.5; §10.2 pp.37-38 |

Junction -40 to 150 C, storage -65 to 150 C (§6.1 p.4). ESD HBM ±5 kV on VS, OUT and GND, ±4 kV
on the other pins, CDM ±750 V (§6.2 p.4). AEC-Q100-012 grade A, one million short-to-GND cycles
(§8.2.2.2 pp.34-35). ISO 7637-2:2011 pulses 1 (-112 V), 2a (+55 V), 2b, 3a (-220 V) and 3b (+150 V)
and the ISO 16750-2 load dump test B at 45 V passed status II, tested by a third party with no
capacitors on VS or OUT and the GND network of 1 kOhm plus a BAS21-7-F (§8.2.2.3 Tables 5-6 p.35).
