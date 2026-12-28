# TPS631000DRLR — 1.6 V–5.5 V input, 1.5 A buck-boost, adjustable 1.2 V–5.3 V, 2 MHz, MODE pin for power save or forced PWM (SOT-583, DRL)

- datasheet: datasheet.pdf — Texas Instruments SLVSFH3C, October 2021, revised August 2026
- package: DRL (SOT-5X3, TI's name for SOT-583), 8 pins, 0.5 mm pitch, no thermal pad; pin numbers from Figure 4-1 and Table 4-1, p.3. JLC's symbol for C5219190 numbers the pins the same way
- supply pin: 4 (VIN)
- extracted: 2026-12-27, by Claude from the datasheet; not measured.

Recommended operating conditions (§5.3, p.4): VIN 1.6 to 5.5 V (above 1.65 V to start, p.1);
VOUT 1.2 to 5.3 V; TJ -40 to 125 °C. Absolute maximum (§5.1, p.4): VIN, LX1, LX2, VOUT, EN, FB
and MODE -0.3 to 6 V; LX1 and LX2 -2 to 7 V for under 10 ns; TJ -40 to 150 °C; Tstg -65 to
150 °C. ESD HBM ±1000 V, CDM ±500 V (§5.2, p.4). Output current 1.5 A at VIN ≥ 2.7 V and 2 A at
VIN ≥ 3 V, both for 3.3 V out (p.1; Figure 7-2, p.14, the typical curve over input voltage).
Q1 peak current limit 2.6/3/3.35 A sourcing, -0.7/-0.55/-0.45 A sinking at VIN 3.3 V (p.5).
Switching 1.8/2/2.2 MHz (p.5). Quiescent 8 µA typ into VOUT plus 0.15 µA typ (6.1 max) into
VIN, not switching; shutdown 0.5 µA typ, 0.9 max at 25 °C (p.5). UVLO on VIN rising
1.5/1.55/1.599 V, falling 1.4/1.45/1.499 V (p.5). Soft start: 0.87 ms typ (1.5 max) from EN to
the ramp, then a 6.42/7.55/8.68 ms ramp (p.5; §6.3.2, p.7). Thermal shutdown is described
(§6.3.6.4, p.8) with no threshold given.

Output capacitance, effective (after DC bias and tolerance) (§5.3, p.4): for 1.2 V ≤ VOUT ≤
3.6 V at least 10.4 µF, 16.9 µF nominal at 3.3 V out; for 3.6 V < VOUT ≤ 5.3 V at least
7.95 µF, 10.6 µF nominal at 5 V out; 330 µF maximum in that table, while §7.2.2.3 (p.12) says
there is no upper limit. TI's recommended part is one 47 µF 0805 (GRM219R60J476ME44, 6.3 V) close
to VOUT and GND (Table 7-3, p.12). Input capacitance at least 4.2 µF effective (§5.3, p.4);
22 µF X5R or X7R recommended at VIN and GND (§7.2.2.4, p.12).

Inductor (§5.3, p.4; §7.2.2.2, p.11–12): 0.7 to 1.3 µH effective, 1 µH nominal. Saturation
current 20 % above the boost-mode peak of Equation 3, taken at the minimum input voltage:
IPEAK = IOUT / (η × (1 - D)) + VIN × D / (2 × f × L), D = (VOUT - VIN) / VOUT, η 0.9 if not
known. (The equation's note says f is 2.2 MHz typical; the electrical table's typical is 2 MHz,
2.2 MHz its maximum, which gives the larger peak.) Table 7-2: DFE252012P-1R0M=P2 (Murata,
1 µH, 4.3 A, 42 mΩ) and HTEK20161T-1R0MSR (Cyntec, 4.2 A, 43 mΩ) for the full output current;
MAKK2016T1R0M and DFE18SAN1R0ME0 do not support the full output current.

The sheet has no device comparison table: TPS631000 is one device. TPS631000DRLR is that device
in the DRL package (SOT-5X3, 8 pins) on a 4000-piece large reel, the R; TPS631000DRLR.A is the
same with SN finish; marking 2N4W (Package Option Addendum, p.22).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VOUT | power_out | out | Abs max -0.3 to 6 V; recommended 1.2 to 5.3 V | Power stage output. Output OVP at 5.55/5.75/5.95 V turns the power stage off, switch nodes high impedance. Load disconnect in shutdown; reverse current into VOUT with VIN 0 V and EN low 0.8 µA typ, 2 µA max at 25 °C, 12 µA max over temperature. Supplies the 8 µA quiescent current. Effective output capacitance at least 10.4 µF (VOUT up to 3.6 V) or 7.95 µF (above 3.6 V), see above | Table 4-1 p.3; §5.1 p.4; §5.3 p.4; §5.5 p.5; §6.3.6.2 p.8 |
| 2 | LX2 | power_out | - | Abs max -0.3 to 6 V; -2 to 7 V under 10 ns | Switch node of the boost stage: the inductor's output end. Keep FB away from it | Table 4-1 p.3; §5.1 p.4; §7.4.1 p.18 |
| 3 | LX1 | power_out | - | Abs max -0.3 to 6 V; -2 to 7 V under 10 ns | Switch node of the buck stage: the inductor's input end. Q1 peak current limit 2.6/3/3.35 A sourcing | Table 4-1 p.3; §5.1 p.4; §5.5 p.5 |
| 4 | VIN | power_in | in | Abs max -0.3 to 6 V; recommended 1.6 to 5.5 V | Supply input. UVLO rising 1.5/1.55/1.599 V, falling 1.4/1.45/1.499 V; start-up needs above 1.65 V. Input OVP at 5.55/5.75/5.95 V stops forced-PWM reverse current into the input. At least 4.2 µF effective; 22 µF X5R/X7R at the pin recommended | Table 4-1 p.3; §5.1 p.4; §5.3 p.4; §5.5 p.5; §6.3.6.1 p.8; §7.2.2.4 p.12 |
| 5 | EN | logic_in | in | Abs max -0.3 to 6 V | High enables, low disables (load disconnected). Thresholds rising 0.77/0.98/1.2 V, falling 0.5/0.66/0.76 V, hysteresis 300 mV typ; input current ±0.25 µA max high, ±0.1 µA max low, ±0.3 µA max at 5.5 V, with no pull-up resistor. No internal pull is given and the pin must not be left floating: an open pin is undefined. Its absolute maximum is the same 6 V as VIN's, so tying it to VIN keeps it in rating; or drive it from logic. Output ramp starts 0.87 ms typ after EN rises | Table 4-1 p.3; §5.1 p.4; §5.5 p.5; §6.3.2 p.7; §6.4 p.9 |
| 6 | MODE | logic_in | in | Abs max -0.3 to 6 V | Low: power save (auto PFM) at light load; PFM entry at 145 mA typ falling output current. High: forced PWM at all loads, least ripple, reverse current allowed down to the -0.55 A sink limit. Same thresholds and input current as EN. Must not be left floating: an open pin is undefined. Tie to GND or VIN, or drive it | Table 4-1 p.3; §5.1 p.4; §5.5 p.5; §6.3.4 p.7; §6.3.6.1 p.8 |
| 7 | GND | ground | - | 0 V | Power ground; input and output capacitors return here as close as possible | Table 4-1 p.3; §7.4.1 p.18 |
| 8 | FB | analog_in | in | Abs max -0.3 to 6 V | Regulates to 495/500/505 mV. VOUT = 0.5 V × (1 + R1/R2), R1 from VOUT to FB, R2 from FB to GND no more than 100 kΩ; 91 kΩ with 511 kΩ gives 3.3 V, 806 kΩ gives 5 V. Keep the trace away from LX1 and LX2 | Table 4-1 p.3; §5.1 p.4; §5.5 p.5; §6.3.3 p.7; §7.2.2.5 Table 7-5 p.13; §7.4.1 p.18 |

## Absolute maximum ratings

Over the operating junction temperature range (§5.1, p.4).

- VIN, LX1, LX2, VOUT, EN, FB, MODE to GND — -0.3 V to 6 V
- LX1, LX2 for under 10 ns — -2 V to 7 V
- TJ — -40 to 150 °C (recommended -40 to 125 °C, §5.3)
- Tstg — -65 to 150 °C

## Thermal

RθJA 132.7 °C/W, RθJC(top) 43.8, RθJB 27.3, ψJT 1.2, ψJB 26.6 °C/W (§5.4, p.4).
