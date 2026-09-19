# TPS27S100BRRKR — TI 40 V, 80 mOhm single-channel high-side switch, current-monitor version (B), WQFN-16 with pad

- datasheet: datasheet.pdf — TI TPS27S100x, SLVSE42B (Rev. B), October 2017, revised September 2019
- package: WQFN-16_L4.0-W3.5-P0.50-BL-EP — the filed name; TI's RRK (16-pin QFN, 4.0 x 3.5 mm) with exposed thermal pad, numbered 17 in the symbol
- supply pin: 9, 10, 11, 12 (IN); ground 2 (GND)
- extracted: 2026-09-19

Drafted by Claude from the datasheet, 2026-09-19; Chris to ratify.

Version B has the analog current-monitor output IMON on pin 16 where version A has the
open-drain FLT (Pin Functions p.3). The filed symbol (part.json, LCSC C1849486) numbers
1 NC, 2 GND, 3 EN, 4 NC, 5-8 OUT, 9-12 IN, 13 NC, 14 DIAG_EN, 15 ILIM, 16 IMON, 17 EP, which
matches the TPS27S100B RRK column pin for pin. The industrial sibling of the TPS1H100B-Q1:
the same 100 mOhm, 4 A, 50-70 V clamp, K_IMON 500 and K_ILIM 2000, in a different package,
without AEC-Q100 and without the ISO 7637-2 pulse tests the Q1 part's datasheet carries.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 9,10,11,12 | IN | power_in | in | 40 V abs max; 5 to 40 V operating; 48 V for transients under 400 ms | drain of the switch, supply side. No negative abs max is given: reverse polarity is met with a series diode (Fig. 31) or the 1 kOhm-plus-diode GND network (Fig. 32), and then 3 A of reverse current for t < 60 s (IR2). UVLO: restart 3.5-4.0 V rising, shutdown 3.0-3.5 V falling, 0.5 V hysteresis. Operating current 2.5 mA typ / 3.2 mA max (EN high, DIAG_EN low, VIN < 30 V, TJ < 125 C), 5 mA max to 40 V and 150 C, 10 mA with a 24 Ohm load; standby 2 uA typ at 24 V, 25 C; 1.2 mA max with DIAG_EN high and EN low. RDS(on) 120 mOhm max down at VIN 3.5 V | §6.1 p.4; §6.3 p.4; §6.5 p.6; §7.3.4.7 p.22 |
| 2 | GND | ground | - | 0 V reference; -250 to 100 mA abs max for t < 2 min | with a GND network the device GND sits about 0.6 V above board GND (the diode must be under 0.6 V forward); ILIM's resistor then returns to device GND, and TI asks at least 4.7 kOhm in each I/O pin. Loss of GND (device or module) shuts the output off | §6.1 p.4; §7.3.2 p.17; §7.3.4.6 p.21; §7.3.4.7 p.22 |
| 3 | EN | logic_in | in | -0.3 to 7 V abs max; 0 to 5 V operating; -10 mA abs max | VIH 2 V min, VIL 0.8 V max; 500 kOhm internal pulldown, so an undriven EN holds the output off. TI asks a series resistor from the MCU: 4.7 kOhm at 3.3 V, 10 kOhm at 5 V (§7.3.4.8) | §6.1 p.4; §6.5 p.6; §7.3.4.8 p.23 |
| 14 | DIAG_EN | logic_in | in | -0.3 to 7 V abs max; 0 to 5 V operating; -10 mA abs max | same thresholds as EN; 150 kOhm internal pulldown. Low: IMON is high impedance and the diagnostics are off; with EN on, protection stays (Table 2) | §6.1 p.4; §6.5 p.6; Table 2 p.19 |
| 5,6,7,8 | OUT | power_out | out | VIN minus 70 V to VIN; 4 A nominal | source of the NMOS switch, to the load. The clamp below VIN is 50 V min, 70 V max. RDS(on) 80 mOhm typ / 100 mOhm max at 25 C, 166 mOhm max at TJ 150 C. Internal current limit 7-13 A; under thermal shutdown the limit drops to 5 A internal or 50 % of the external setting. On inductive turn-off OUT is clamped at VIN minus VDS(clamp), 50-70 V; single-pulse switch-off energy 70 mJ max at 13.5 V, 8 mH, TJ 150 C (note 3). Off-state leakage 0.5 uA max at 24 V, 25 C; off-state open-load sink -150 uA. Body diode VF 0.7 V typ at -0.2 A; OUT above IN: 2 A for t < 60 s (IR1) | §6.1 p.4; §6.5 p.6; §7.3.3 p.18 |
| 15 | ILIM | analog_out | out | 0 to 1.233 V; -0.3 to 7 V abs max | sources IOUT/2000 into RILIM to device GND; the loop regulates at VILIM(th) 1.233 V, so ILIM = 1.233 x 2000 / RILIM (Eq. 2). Accuracy ±20 % at ≥ 0.5 A (25-150 C), ±28 % cold; ±15 % / ±18 % at ≥ 1.6 A; for overloads above 1.5x the setting; TI recommends settings above 500 mA. Tie to GND for the internal limit alone. A fast trip opens the channel in under 1 us on a hard short, before the loop is up | §6.1 p.4; §6.5 p.7 notes 2-3; §7.3.2 p.17 |
| 16 | IMON | analog_out | out | 0 to 4.9 V; -2.7 to 6.5 V abs max | sources IOUT/500 into RIMON to GND: VIMON = IOUT x RIMON / 500, linear 0-4 V for IOUT 0-4 A at VIN ≥ 5 V (Eq. 1). Accuracy ±3 % at ≥ 1 A, ±5 % at ≥ 0.1 A, ±8 % at ≥ 50 mA, ±12 % at ≥ 25 mA, ±80 % at ≥ 5 mA. Faults (current limit, thermal shutdown or swing, off-state open load or short to supply) pull IMON to VIMON(H) 4.3-4.9 V at VIN ≥ 7 V, min(VIN-0.8, 4.3) at VIN ≥ 5 V, with at least 10 mA of drive. On-state open load or short to supply reads near 0. High impedance with DIAG_EN low. Settles in 10 us after DIAG_EN, 150 us after EN rises, 180 us after EN falls under current limit | §6.1 p.4; §6.5 p.7; §6.6 p.8; §7.3.1 pp.15-16; Table 1 pp.18-19 |
| 1,4,13 | NC | nc | - | - | no internal connection; leave floating | p.3 Pin Functions |
| 17 | EP | passive | - | - | thermal pad: to device GND or floating. RθJA 42.7 C/W, RθJC(top) 31.3, RθJB 16.5 C/W for RRK on JEDEC 2s2p | p.3 Pin Functions; §6.4 pp.4-5 |

Junction -40 to 150 C abs max, 125 C recommended; storage -65 to 150 C (§6.1, §6.3 p.4).
Thermal shutdown 175 C, reset at 155 C; thermal swing trips on a 60 C rise of the FET over the
logic, 10 C hysteresis (§6.5 p.7, §7.3.4.4 p.20). ESD HBM ±5 kV on IN, OUT and GND, ±4 kV on the
other pins, CDM ±750 V; IEC 61000-4-2 ±16 kV contact and air, IEC 61000-4-4 ±4 kV, IEC 61000-4-5
±1 kV through 42 Ohm on IN and OUT, tested with 47 uF and 100 nF on the input, 22 nF on the
output and an SM15T30A TVS at the input, 24 V, EN high (§6.2 p.4 note 2). Off-state open-load
detection wants a 15 kOhm pull-up from OUT to IN (§7.3.4.2 p.19).
