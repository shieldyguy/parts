# TPS1H200AQDGNRQ1 — TI 40 V, 200 mOhm single-channel smart high-side switch, digital FAULT output, HVSSOP-8 PowerPAD

- datasheet: datasheet.pdf — TI TPS1H200A-Q1, SLVSEE0E (Rev. E), February 2018, revised May 2026
- package: EMSOP-8_L3.0-W3.0-P0.65-LS4.9-BL-EP-A — the filed name; TI's HVSSOP-8 (DGN) with exposed thermal pad, numbered 9 in the symbol
- supply pin: 8 (VS); ground 6 (GND)
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

This part has no analog current-sense output: its diagnostics are the open-drain FAULT pin
(§6.1 p.10, "full diagnostics with the digital status output"). CL carries IOUT/2500 into its
resistor (Figure 6-1 p.11), but the datasheet specifies that ratio only as a current-limit
setting. For sense into an ADC the sibling is TPS1H100BQPWPRQ1 (CS pin). The filed symbol
(part.json, LCSC C2653785) numbers 1 IN, 2 DIAG_EN, 3 FAULT#, 4 CL, 5 DELAY, 6 GND, 7 OUT, 8 VS,
9 EP, matching Figure 4-1 (p.3).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 8 | VS | power_in | in | -36 to 42 V abs max; 4 to 40 V operating | drain of the switch. 42 V holds for t < 400 ms; -36 V reverse for t < 1 minute with the GND pin on 1 kOhm in parallel with a diode (note 3). Operating current 5 mA max at 0.5 A load; standby 0.5 uA at 25 C, 3 uA at 125 C; 3 mA with DIAG_EN high and IN low. UVLO restart 3.5-4.0 V, shutdown 3.0-3.4 V | §5.1 p.4; §5.3 p.4; §5.5 p.5 |
| 6 | GND | ground | - | 0 V reference; -100 to 250 mA abs max | for t < 2 minutes. With a GND network the CL resistor must return to device GND (§6.3.1 note p.11) | §5.1 p.4; §6.3.1 p.11 |
| 1 | IN | logic_in | in | -0.3 V to VS abs max; 0 to 40 V operating | VIH 1.8 V min, VIL 0.8 V max; 150-400 kOhm pulldown; pin current -10 mA abs max. 40 V rating lets stand-alone designs tie IN to VS (§6.3.3). TI asks 4.7 kOhm in series from a 3.3 V MCU (§6.3.6.6) | §5.1 p.4; §5.3 p.4; §5.5 p.6; §6.3.6.6 p.20 |
| 2 | DIAG_EN | logic_in | in | -0.3 V to VS abs max; 0 to 40 V operating | thresholds as IN; 350-850 kOhm pulldown. Low with IN low: standby, no diagnostics (Table 6-3) | §5.1 p.4; §5.5 p.6; Table 6-3 p.15 |
| 7 | OUT | power_out | out | VS-65 to VS; 2.5 A nominal; 42 V abs max | source of the switch. RDS(on) 200 mOhm at 25 C, 400 mOhm max at TJ 150 C. VDS clamp 45-65 V on inductive turn-off; single-pulse switch-off energy 40 mJ max at VS 13.5 V, L 8 mH, TJ 150 C (note 4). Internal limit 3.5-6 A. Body diode VF 0.3-1 V at -0.15 A; reverse current source-to-drain 2 A for t < 60 s at 25 C in short to battery (IR1). Off leakage 3 uA max. Slew 0.1-0.6 V/us, delays 20-90 us | §5.1 p.4; §5.5 pp.5-6; §5.6 p.7; §6.3.6.2 p.17 |
| 4 | CL | analog_out | out | 0 to 0.8 V; -0.3 to 7 V abs max | IOUT/2500 into RCL; limit when VCL reaches 0.8 V, so RCL = 0.8 x 2500 / ILIM. Accuracy ±20% at ≥ 0.25 A, ±15% at ≥ 0.5 A, ±10% at 1.5-5 A, with VS-VOUT ≥ 2.5 V. Tie to GND for the internal limit. Pin current 6 mA abs max | §5.1 p.4; §5.5 p.6; §6.3.1 pp.10-11 |
| 5 | DELAY | analog_in | in | -0.3 to 7 V abs max | behavior on current limit: to GND = holding; capacitor to GND = latch off after 300-500 us plus CDELAY x 1.45 V / 4.5 uA (3.3 uF gives 1 s max); pulled above 2.7 V = auto-retry, 35-45 ms on, 0.8-1.2 s off. Internal pullup; pin current -60 mA abs max | §5.1 p.4; §5.5 pp.6-7; §6.3.2 pp.11-13 |
| 3 | FAULT# | logic_od | out | 0 to 5 V operating; -0.3 to 7 V abs max | open drain, low on current limit, thermal shutdown or swing, open load or short to battery; 0.2 V max at 2 mA; held 8.5 ms after the cause clears (tFAULT). Pin current -30 to 10 mA abs max. Floating if unused | §5.1 p.4; §5.3 p.4; §5.5 p.6; Table 6-2 p.14 |
| 9 | EP | passive | - | - | thermal pad, to device GND or floating. RθJA 47.4 C/W | p.3 Pin Functions; §5.4 p.5 |

Junction -40 to 150 C, storage -65 to 150 C (§5.1 p.4). ESD HBM ±3 kV on VS, OUT and GND, ±2 kV
elsewhere, CDM ±750 V (§5.2 p.4). The EVMs (SLVUBF0, SLVUB86) carry no TVS and report no
transient tests; unlike TPS1H100-Q1 this datasheet claims no ISO 7637-2 certification.
