# TPS54202DDCR — 4.5 V–28 V input, 2 A synchronous buck, adjustable, 500 kHz, internally compensated

- datasheet: Texas Instruments SLVSD26C, April 2016, revised February 2026 (read on ti.com by section; no PDF filed yet)
- package: SOT-23-6 thin, TI's DDC (6 pins). The filed footprint SOT-23-6_L2.9-W1.6-P0.95-LS2.8-BL is JLC's for C191884; TI's outline drawing (MPDS124) was not read against it. Pin 1 is GND (Figure 4-1, Table 4-1)
- supply pin: 3 (VIN)
- extracted: 2026-12-25

Sources are section, table, figure and equation numbers of SLVSD26C as ti.com's document viewer
shows it on 2026-12-25, with no page numbers: the PDF is not in this folder.

Adjustable only: FB regulates to 0.596 V and the output is set by a divider. Synchronous, both
FETs inside (148 mΩ high side, 78 mΩ low side, typical at 25 °C), so there is no catch diode.
Internally compensated, no COMP pin; soft-start is internal, 5 ms typical. Not pin-compatible
with the AP63203WU-7 on the same body: that part is FB 1, EN 2, VIN 3, GND 4, SW 5, BST 6.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | GND | ground | - | 0 V | Source of the low-side FET and the controller's ground. The feedback divider returns to this pin at a single point | Table 4-1; §7.4.1 |
| 2 | SW | power_out | out | Abs max -0.3 V to 30 V, -5 V for a 20 ns transient; recommended -0.1 V to 28 V | Switch node between the two FETs: the inductor and the boot cap's other end. High-side current limit 2.5/3.2/3.9 A, low-side sourcing limit 2/3/4.3 A; an overload longer than 512 cycles shuts the part down, and it restarts after 16384 cycles | Table 4-1; §5.1; §5.3; §5.5; §5.6; §6.3.11.2 |
| 3 | VIN | power_in | in | Abs max -0.3 V to 30 V; recommended 4.5 V to 28 V | Drain of the high-side FET. UVLO rising 3.9/4.2/4.4 V, falling 3.4/3.7/3.9 V, hysteresis 400/480/560 mV. Non-switching quiescent 45 µA typ (EN 5 V, FB 1 V); shutdown 3 µA typ (EN at GND). A ceramic over 10 µF at the pin, rated above the maximum input; 0.1 µF beside it is optional | Table 4-1; §5.1; §5.3; §5.5; §7.2.3.1 |
| 4 | FB | analog_in | in | Abs max -0.3 V to 7 V; recommended -0.1 V to 5.5 V | Regulates to 0.581/0.596/0.611 V (VIN 12 V, TJ -40 to 125 °C). VOUT = 0.596 V × (R2/R3 + 1), R2 about 100 kΩ, 1 % or better. Above 108 % of the reference the high-side FET is forced off, and released under 104 % | Table 4-1; §5.1; §5.3; §5.5; §6.3.8 Eq. 3; §6.3.13 |
| 5 | EN | logic_in | in | Abs max -0.3 V to 7 V; recommended -0.1 V to 5.5 V | Rising threshold 1.21 V typ, 1.28 V max; falling 1.1 V min, 1.19 V typ. An internal pull-up of 0.7 µA typ (at 1 V) enables the part with the pin left open; 1.55 µA more flows once the pin is over its threshold, which is the hysteresis of a UVLO divider. Driven only by an open drain or open collector, or by a divider from VIN (Figure 6-1, Eq. 1 and 2). It may not be tied straight to a VIN above 5.5 V | Table 4-1; §5.1; §5.3; §5.5; §6.3.5 |
| 6 | BOOT | power_in | in | BOOT to SW: abs max -0.3 V to 7 V; recommended -0.1 V to 5.5 V | Supply of the high-side gate drive: 0.1 µF ceramic, X7R or X5R, from BOOT to SW. The part runs to 100 % duty while BOOT to SW stays over 2.1 V typ | Table 4-1; §5.1; §5.3; §6.3.10 |

## Absolute maximum ratings

Over operating free-air temperature. Stress ratings: operation is not implied at them (§5.1).

- VIN to GND — -0.3 V to 30 V
- EN to GND — -0.3 V to 7 V
- FB to GND — -0.3 V to 7 V
- BOOT to SW — -0.3 V to 7 V
- SW to GND — -0.3 V to 30 V; -5 V to 30 V for a 20 ns transient
- TJ junction — -40 to 150 °C, against a 125 °C recommended ceiling (§5.3)
- Tstg storage — -65 to 150 °C
- ESD, human-body model ±2500 V and charged-device model ±1500 V (§5.2)

## The rest of the envelope

- Switching frequency 390/500/630 kHz, spread ±6 % about its centre (§5.5; §6.3.12).
- Minimum on time 110 ns typ at 1 A (§5.6): at 28 V in and 3.3 V out the on time is
  3.3 / 28 / 630 kHz = 187 ns at the fastest oscillator, so 3.3 V is reachable over the whole input range.
- Soft-start 5 ms typ, internal (§5.6; §6.3.9).
- Error amplifier 240 µA/V typ into an internal 30 kΩ + 2.2 nF, 2 pF across it (§6.3.3; §6.2 block diagram).
- Pulse skipping starts when the peak switch current falls to 300 mA typ (§5.5; §6.4.2).
- Thermal shutdown 160 °C typ rising, 10 °C hysteresis, not production tested (§5.5).
- RθJA 118.6 °C/W on the JEDEC board, 57.2 °C/W on TI's EVM; RθJC(top) 63.6, RθJB 34.4,
  ψJT 18.5, ψJB 33.7 °C/W (§5.4).
- §5.5 also prints "Hiccup time 32768 cycles" under over-temperature protection; §5.6 and
  §6.3.11.2 give 512 cycles of waiting and 16384 before the restart. Both are as printed.
