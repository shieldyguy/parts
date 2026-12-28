# TPS629203DRLR — 3 V–17 V input, 300 mA synchronous buck, DCS-Control, 4 µA IQ, FB divider or 18 VSET outputs, 1 or 2.5 MHz

- datasheet: datasheet.pdf — Texas Instruments SLVSGE2, March 2022 (initial release)
- package: SOT-5X3 (DRL), which JLC calls SOT-583: 8 pins, 0.5 mm pitch, 1.60 mm × 2.10 mm (p.1), no thermal pad; pin numbers from Figure 6-1 and Table 6-1, p.3. The filed footprint is JLC's; TI's land pattern (p.49) was not compared with it. Marking T03C (p.44)
- supply pin: 6 (VIN)
- extracted: 2026-12-27, by Claude from the datasheet; not measured.

Recommended operating conditions (§7.3, p.4): VIN 3.0 to 17 V; VO 0.4 to 5.5 V; IOUT 0 to
0.3 A; effective input capacitance 3 µF min, 4.7 µF nominal; effective output capacitance
10 to 100 µF, 22 µF nominal (more is allowed with series resistance); inductance 1.0 to
4.7 µH, 2.2 µH nominal (1.0 µH not for 1 MHz); PG sink 1 mA max; TJ -40 to 125 °C.
Absolute maximum (§7.1, p.4): VIN, EN, PG, MODE/S-CONF -0.3 to 18 V; SW -0.3 V to VIN + 0.3 V
while switching, -3 to 23 V for under 10 ns; FB/VSET and VOS -0.3 to 6 V; PG 10 mA;
Tstg -65 to 150 °C. ESD HBM ±2000 V, CDM ±500 V (§7.2, p.4). UVLO rising 2.85/2.95/3.0 V,
falling 2.65/2.75/2.85 V (§7.5, p.5). Quiescent 4 µA typ not switching (power save), 5 mA typ
switching in forced PWM at 12 V to 1.2 V; shutdown 0.25 µA typ, 1.5 µA max (§7.5, p.5).
Thermal shutdown 170 °C typ, 20 °C hysteresis (§7.5, p.5). RθJA 120 °C/W on the JEDEC board,
60 °C/W on TI's EVM; RθJC(top) 45, RθJB 25, ΨJT 1, ΨJB 20 °C/W (§7.4, pp.4-5).

Output set two ways, chosen by the MODE/S-CONF pin at start-up (§8.3.1, p.11; §8.3.2-8.3.3,
p.12): external FB divider, FB regulates to 0.6 V, 0.6 to 5.5 V out; or VSET, the output
sensed at VOS through an internal divider and chosen by one resistor from FB/VSET to GND
(Table 8-2, p.13), 0.4 to 5.5 V out, ±1 % over -40 to 125 °C (§7.5, p.6).

Fixed 3.3 V with one resistor (Table 8-1, p.11; Table 8-2, p.13; Figure 8-3, p.12): MODE/S-CONF
to GND through 27.4 kΩ 1 % (VSET, auto PFM/PWM with AEE up to 2.5 MHz, output discharge on);
FB/VSET left open, or 249 kΩ or more to GND, which Table 8-2 reads as 3.3 V; VOS to the
positive pin of the output capacitor; EN driven, or tied to VIN at the input capacitor (§11.1,
p.40); PG pulled up or tied to GND or left open; 2.2 µH, 22 µF out, 4.7 µF in (Table 9-1,
p.19; Table 9-3, p.21). 64.9 kΩ on MODE/S-CONF gives the same at a fixed 1 MHz instead (row
13). The same 3.3 V from the FB divider: MODE/S-CONF to GND, 619 kΩ from VOUT to FB/VSET over
137 kΩ to GND, 3.311 V (Table 9-2, p.20).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | FB/VSET | analog_in | in | Abs max -0.3 to 6 V | Its role is set by the MODE/S-CONF reading. FB (MODE/S-CONF at GND, HIGH, or 7.50 k to 22.1 k): feedback from a divider, regulates to 0.6 V, ±0.5 % at 25 °C, -1 %/+0.5 % over -40 to 125 °C; R1 = R2 × (VOUT/0.6 - 1), R2 300 kΩ or less (2 µA in the divider at least); leakage 1 nA typ, 100 nA max; a feedforward capacitor across R1 is optional. VSET (MODE/S-CONF 27.4 k to 124 k): one E96 1 % resistor to GND, read once at start-up after the MODE/S-CONF reading and not again until EN is toggled: GND 1.2 V; 4.87 k 0.4 V; 6.04 k 0.6 V; 7.50 k 0.8 V; 9.31 k 0.85 V; 11.5 k 1.0 V; 14.3 k 1.1 V; 17.8 k 1.25 V; 22.1 k 1.3 V; 27.4 k 1.35 V; 34.0 k 1.8 V; 42.2 k 1.9 V; 52.3 k 2.5 V; 64.9 k 3.8 V; 80.6 k 5.0 V; 100 k 5.1 V; 124 k 5.5 V; 249 k or more, or open, 3.3 V. In FB mode an open pin is not described | Table 6-1 p.3; §7.1 p.4; §7.5 p.6; §8.3.2-8.3.3 p.12; Table 8-2 p.13; §9.2.2.2 Table 9-2 p.20; §9.2.2.3.1 p.21 |
| 2 | PG | logic_od | out | Abs max -0.3 to 18 V, 10 mA; sink 1 mA max recommended | Open-drain power good: pulled up to any voltage up to the recommended input voltage. High impedance when the output is on target; low when VFB is under 93 % (89 to 96) falling or before 96 % (93 to 99) rising, and with EN low, in UVLO or in thermal shutdown while VIN is above 1.8 V; undefined below 1.8 V. 32 µs delay; 0.1 V max at 1 mA; 10 Ω pulldown; leakage 1 µA max at 5 V. Unused: tie to GND or leave open | Table 6-1 p.3; §7.1 p.4; §7.3 p.4; §7.5 p.5; §8.3.5 Table 8-3 p.14 |
| 3 | VOS | analog_in | in | Abs max -0.3 to 6 V | Output sense, straight to the positive pin of the output capacitor; in VSET operation the only feedback. The output discharge resistor sits on this pin: 7.5 Ω typ, 20 Ω max when the discharge-on option is chosen and EN is low (also in thermal shutdown and UVLO), active only after the part has been enabled once, and down to about 2 V of VIN. Needs some output ripple: very large low-ESR ceramic capacitance straight at the output is not recommended (10 mΩ of trace to distributed loads at least) | Table 6-1 p.3; §7.1 p.4; §7.5 p.6; §8.3.6 p.14; §9.2.2.3.3.1 p.22; §9.3.1 p.38 |
| 4 | SW | power_out | out | Abs max -0.3 V to VIN + 0.3 V switching; -3 to 23 V for under 10 ns | Switch node to the inductor. High-side 250 mΩ, low-side 85 mΩ typ. High-side current limit 0.8/1.1/1.4 A, low-side 0.5/0.9/1.3 A, sink limit 0.8/1.0/1.2 A; the peak may exceed the static limit by (VIN - VOUT)/L × 50 ns. Inductor ripple should stay under 1.6 A. Minimum on time 40 ns, minimum off time 80 ns typ, then 100 % mode with the high side held on. Leakage 0.1 µA typ, 5 µA max with EN low | Table 6-1 p.3; §7.1 p.4; §7.5 p.5; §8.3.8 pp.14-15; §8.4.1 p.15; §8.4.4 p.17 |
| 5 | GND | ground | - | reference for every voltage | Ground; the pins carry the heat, thermal vias on VIN, GND and SW | Table 6-1 p.3; §11.1 p.40 |
| 6 | VIN | power_in | in | Abs max -0.3 to 18 V; 3.0 to 17 V recommended | Supply. 4.7 µF ceramic (3 µF effective min) as close as possible between VIN and GND; TI's part is 25 V X7R 1206. UVLO rising 2.95 V typ, falling 2.75 V typ | Table 6-1 p.3; §7.1 p.4; §7.3 p.4; §7.5 p.5; §9.2.2.3.3.2 pp.22-23 |
| 7 | EN | logic_in | in | Abs max -0.3 to 18 V | Precise enable: rising 0.97/1.0/1.03 V, falling 0.87/0.9/0.93 V; leakage 3 nA typ, 300 nA max at EN = VIN. Low is shutdown with both FETs and the control off. Do not leave unconnected: the sheet says it must be terminated. An internal pulldown holds it low while off and is disconnected once the part is up. Driveable by logic, an RC delay, or a divider from VIN as a UVLO; tied to VIN, the tie is made at the input capacitor. Start-up 700 to 1500 µs (FB) or 1000 to 1800 µs (VSET) from EN rising to first switching, then 600 µs typ, 700 µs max soft start | Table 6-1 p.3; §7.1 p.4; §7.5 pp.5-6; §8.3.4 p.13; §11.1 p.40 |
| 8 | MODE/S-CONF | analog_in | in | Abs max -0.3 to 18 V | Read once at start-up before soft start. A level: GND (VIL 0.15 V max) is external FB, auto PFM/PWM with AEE up to 2.5 MHz, discharge on; HIGH (VIH 1.0 V min in §7.5, "> 1.8 V" in Table 8-1) is external FB, forced PWM 2.5 MHz, discharge on; with a level the mode may be changed while running. A resistor to GND (E96 1 %, ±200 ppm/°C or better) fixes the setting until the next start: 7.50 k FB/AEE/no discharge; 9.31 k FB/FPWM 2.5 MHz/no discharge; 11.5 k FB/auto 1 MHz/discharge; 14.3 k FB/FPWM 1 MHz/discharge; 17.8 k FB/auto 1 MHz/no discharge; 22.1 k FB/FPWM 1 MHz/no discharge; 27.4 k VSET/AEE/discharge; 34.0 k VSET/FPWM 2.5 MHz/discharge; 42.2 k VSET/AEE/no discharge; 52.3 k VSET/FPWM 2.5 MHz/no discharge; 64.9 k VSET/auto 1 MHz/discharge; 80.6 k VSET/FPWM 1 MHz/discharge; 100 k VSET/auto 1 MHz/no discharge; 124 k VSET/FPWM 1 MHz/no discharge. What an open pin does is not given; it is not to be left open. Tied to VIN, the tie is made at the input capacitor | Table 6-1 p.3; §7.1 p.4; §7.5 p.5; §8.3.1 Table 8-1 p.11; §11.1 p.40 |

## The rest of the envelope

- Auto PFM/PWM: PWM while the load is above half the ripple current, power save below it with
  the frequency falling with load; within about 15 % of VOUT above it does not enter power save
  (§8.4.2, p.16). AEE sets fSW = 10 × VOUT × (VIN - VOUT)/VIN² MHz, up to 2.5 MHz, holding the
  ripple near constant (§8.4.3, Eq. 8, pp.16-17).
- 100 % mode: VIN(min) = VOUT + IOUT × (RDS(on) + RL) (§8.4.4, Eq. 11, p.17).
- Prebiased output: it does not switch until the soft-start ramp reaches the feedback voltage (§8.4.5, p.18).
- Inductor: 2.2 µH nominal; ΔIL(max) = VIN(max)/L(min) × 100 ns; saturation at IOUT(max) + ΔIL/2
  plus about 20 %. TI lists DFE252012PD-2R2M and XGL3530-222ME among others (§9.2.2.3.2,
  Table 9-4, pp.21-22). Output 22 µF X7R or X5R recommended; with 2.2 µH, 100 µF needs an ESR of 10 mΩ or more
  (Table 9-3, p.21).
- Inverting buck-boost: GND to the negative output, -0.4 to -5.5 V out, input range 3 V to
  17 V + VOUT; EN and MODE thresholds are referred to the negative rail (§9.3.2, pp.38-39).
- Pin-compatible with TPS629206 (0.6 A) and TPS629210 (1 A) (p.1; Table 5-1, p.3).
