# TPS62933DRLR — 3.8 V–30 V input, 3 A synchronous buck, adjustable, 200 kHz–2.2 MHz, internally compensated, PFM at light load

- datasheet: datasheet.pdf — Texas Instruments SLUSEA4D, June 2021, revised August 2022 (read on ti.com by section; the PDF filed 2026-12-27)
- package: SOT-583, TI's DRL (8 pins, 0.5 mm pitch, 1.6 mm × 2.1 mm, no thermal pad). The filed footprint SOT-583-8_L2.1-W1.2-P0.50-LS1.6-BR is JLC's for C3200405; TI's outline drawing (MPCS002F) was not read against it. Pin 1 is RT (Figure 7-1, Table 7-1)
- supply pin: 3 (VIN)
- extracted: 2026-12-25

Sources are section, table, figure and equation numbers of SLUSEA4D as ti.com's document viewer
shows it on 2026-12-25, with no page numbers: the PDF is not in this folder.

Adjustable only: FB regulates to 0.8 V and the output is set by a divider. Synchronous, both FETs
inside (76 mΩ high side, 32 mΩ low side, typical at 25 °C; about 109 and 42 mΩ at 125 °C, Figures
8-3 and 8-4), so there is no catch diode. Internally compensated, no COMP pin. This part is the
PFM one with soft start on pin 7. Its twins on the same pads (section 6): TPS62933F, forced
continuous conduction, soft start, no spread spectrum; TPS62933P, PFM with power good on pin 7;
TPS62933O, out-of-audio with power good; TPS62932, 2 A.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | RT | analog_in | in | Abs max -0.3 V to 6 V | Sets the switching frequency, read once when the part is enabled. Tied to GND (under 1 kΩ): 1200 kHz, 1000 min, 1350 max. Open (over 280 kΩ): 500 kHz, 450 to 550. A resistor of 8.9 kΩ to 111 kΩ to GND: 2200 kHz down to 200 kHz (Eq. 2, Figure 9-3) | Table 7-1; §8.1; §8.5; §9.3.5 Table 9-1 |
| 2 | EN | logic_in | in | Abs max -0.3 V to 6 V; recommended -0.1 V to 5.5 V | Rising threshold 1.21 V typ, 1.28 V max; falling 1.1 V min, 1.17 V typ. An internal pull-up of 0.7 µA typ (at 1 V) enables the part with the pin left open; 1.4 µA more flows above the threshold, which is the hysteresis of a UVLO divider (Figure 9-4, Eq. 3 to 5). Driven by an open drain, open collector or GPIO, or by a divider from VIN that keeps the pin under 5.5 V. It may not be tied straight to a VIN above 5.5 V | Table 7-1; §8.1; §8.3; §8.5; §9.3.6 |
| 3 | VIN | power_in | in | Abs max -0.3 V to 32 V; recommended 3.8 V to 30 V | Drain of the high-side FET and the supply of the internal LDO. UVLO rising 3.4/3.6/3.8 V, falling 3.1/3.3/3.5 V, hysteresis 300 mV. Non-switching quiescent 12 µA typ (EN 5 V, FB 0.85 V); shutdown 2 µA typ. A 10 µF ceramic rated above the maximum input and a 100 nF straight across VIN and GND at the pins | Table 7-1; §8.1; §8.3; §8.5; §10.2.2.9; §10.3 |
| 4 | GND | ground | - | 0 V | Source of the low-side FET and the controller's ground. The path to the input capacitor as short as possible; the feedback divider returns here | Table 7-1; §12.1 |
| 5 | SW | power_out | out | Abs max -0.3 V to 32 V DC, -3 V to 33 V for under 10 ns; recommended -0.1 V to 30 V, -3 V to 32 V for under 10 ns | Switch node: the inductor and the boot capacitor's other end. High-side peak limit 4.2/5/5.8 A, low-side valley limit 2.9/3.8/4.5 A; the output it can give is about (4.2 + 2.9) / 2 = 3.55 A at the least (Eq. 11). Below 65 % of the set output for 256 µs it stops for 10.5 soft-start times and starts again (hiccup) | Table 7-1; §8.1; §8.3; §8.5; §9.3.12 |
| 6 | BST | power_in | in | BST to SW: abs max -0.3 V to 6 V; recommended -0.1 V to 5.5 V. BST to GND: SW + 6 V | Supply of the high-side gate drive: 100 nF ceramic, X5R or better, 16 V or more, from BST to SW; up to 10 Ω may go in series to slow the edge. A UVLO on BST to SW pulls SW low to recharge it under 2.5 V typ | Table 7-1; §8.1; §8.3; §9.1; §10.2.2.5 |
| 7 | SS | analog_in | in | Abs max -0.3 V to 6 V | Soft start: 4.5/5.5/6.5 µA into a capacitor to GND, the reference follows the pin up to 0.8 V; tSS = CSS × 0.8 V / 5.5 µA. At least 6.8 nF (1 ms); the pin may not be left open. A divider on it tracks another rail | Table 7-1; §8.1; §8.5; §9.3.7 Eq. 6; §10.2.2.4; §10.3 |
| 8 | FB | analog_in | in | Abs max -0.3 V to 6 V; recommended -0.1 V to 5.5 V | Regulates to 792/800/808 mV at 25 °C, 788 to 812 mV from 0 to 85 °C, 784 to 816 mV from -40 to 150 °C. VOUT = 0.8 V × (1 + RFBT/RFBB), RFBB 10 kΩ recommended, RFBT 10 kΩ to 300 kΩ, 1 %. Leakage 0.15 µA max. Above 115 % (112 to 118) the high-side FET is held off until 110 % | Table 7-1; §8.1; §8.3; §8.5; §9.3.4 Eq. 1; §9.3.11 |

## Absolute maximum ratings

Over the operating junction temperature range. Stress ratings: operation is not implied at them (§8.1).

- VIN to GND — -0.3 V to 32 V
- EN to GND — -0.3 V to 6 V
- FB to GND — -0.3 V to 6 V
- SW to GND — -0.3 V to 32 V DC; -3 V to 33 V for a transient under 10 ns
- BST to GND — -0.3 V to SW + 6 V; BST to SW — -0.3 V to 6 V
- SS to GND — -0.3 V to 6 V
- RT to GND — -0.3 V to 6 V
- TJ junction — -40 to 150 °C, which is also the recommended ceiling (§8.3); above it the life shortens
- Tstg storage — -65 to 150 °C

## The rest of the envelope

- Output 0.8 V to 22 V, 0 to 3 A (§8.3). The output may not exceed the input nor go below ground;
  an input that can fall more than 0.3 V under the output wants a Schottky from VOUT to VIN (§10.3, §11).
- Switching frequency 500 kHz or 1200 kHz by the RT pin, spread ±6 % about its centre at fSW / 128
  (§8.5; §9.3.10). The TPS62933F has no spread (§1).
- Minimum on time 70 ns typ, minimum off time 140 ns typ, maximum on time 7 µs typ, none production
  tested (§8.5). At 1200 kHz and 3.3 V out the on time at 30 V in is 92 ns, 81 ns at the 1350 kHz
  end; past the minimum on time the frequency folds back and the output stays in regulation (§9.3.9,
  §9.4.7, Eq. 13). Near dropout the on time stretches and the frequency falls as far as about
  140 kHz; maximum duty 98 % (§9.1; §9.4.6).
- Light load: below half the ripple current it runs discontinuous, and once a pulse would be under
  the minimum peak current, 0.75 A typ, or the minimum on time, it drops the frequency instead
  (PFM), single pulses whose rate follows the load (§8.5; §9.3.2; §9.4.3). Figure 8-36, 3.3 V out at
  1200 kHz: full frequency above about 0.5 A, about 230 kHz at 0.1 A, 110 kHz at 50 mA, 20 kHz at
  10 mA, read by eye. Figure 10-13: about 90 Hz with no load on the 5 V EVM.
- Reverse (negative) current limit of the TPS62933F 1.2/2.4/3.6 A; its non-switching quiescent
  current is 125 µA (§8.5).
- Inductor: ripple 20 % to 60 % of the 3 A rating, 40 % best; at least about 10 % (0.3 A) or the
  current loop may run subharmonic; saturation ideally at or above the high-side limit (§10.2.2.7).
  Table 10-2 for 3.3 V: 4.7 µH and 40 µF effective at 500 kHz, 2.2 µH and 30 µF effective at
  1200 kHz, 10 µF effective at the least, 31.3 kΩ over 10.0 kΩ.
- Error amplifier and current-sense gains are not given; §9.2 draws RC and CC without values.
  Figure 10-7 measures the 5 V EVM (6.8 µH, 2 × 22 µF, 500 kHz, 3 A) at 49.4 kHz, 57° and -12 dB.
- Thermal shutdown 165 °C typ, 30 °C hysteresis, not production tested (§8.5; §9.3.13).
- RθJA 112.2 °C/W on the JEDEC board, which §8.4 and §10.3 say is not for design; 60.2 °C/W on
  TI's EVM, two layers of 2 oz copper; RθJC(top) 29.1, RθJB 19.3, ψJT 1.6, ψJB 19.2 °C/W (§8.4).
  TI's SLUAAF1 measures the same EVM at 63 °C/W: 79.1 °C at 27.7 °C ambient with 0.816 W in the
  chip, 19 V to 5 V at 3 A and 500 kHz.
