# TPS259470ARPWR — TI 2.7-23 V, 5.5 A eFuse, true reverse current blocking, active current limit, auto-retry, QFN-10 2x2

- datasheet: datasheet.pdf — TI TPS25947xx, SLVSFC9C, October 2020, revised May 2026
- package: RPW, 10-pin HotRod QFN 2 x 2 mm, 0.45 mm pitch (Figure 5-1 p.5). Pins 5 (IN) and 6 (OUT) are
  the large power pads; there is no separate exposed pad.
- supply pin: 5 (IN)
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Variant decode (Device Comparison Table p.4): 470 = adjustable OVLO on pin 2, AUXOFF on pin 3, FLT on
pin 4, active current limit; A = auto-retry after a thermal shutdown (tRST 110 ms, §6.6 p.11). The 472
and 474 variants put OVCSEL/PG/PGTH on the same pins: never copy a row across variants.

Reverse blocking is linear ORing (§7.3.7 p.35): the blocking FET is regulated to hold IN - OUT at
VFWD (4.7 to 16.9 mV at 10 mA) and blocks DC reverse current at any level, not only above a current
threshold; a comparator (VREVTH -22.3 to -36.45 mV, tRCB 1 µs) adds the fast turn-off. With OUT held
1 V above IN, 234 µA typ flows into OUT (IOUTLKG(RCB) p.10).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 5 | IN | power_in | in | -15 to 28 V abs max; 2.7 to 23 V operating | negative limit is the higher of -15 V and (OUT - 21 V); UVP rising 2.44/2.53/2.64 V, falling 2.35/2.42/2.55 V; input slew 100 V/µs rising, 10 V/µs falling max; IQ(ON) 428 µA typ / 610 µA max | §6.1 p.7; §6.3 p.8; §6.5 p.8-9 |
| 6 | OUT | power_out | out | 0 to IN; -0.3 to 28 V abs max | upper limit is the lower of 28 V and (IN + 21 V); -0.8 V allowed for pulses under 1 µs (VOUT,PLS). RON 28.2 mΩ typ at 12 V 3 A 25 C, 45 mΩ max over 2.7-23 V and temperature. OUT leakage 4.86 µA at OUT 12 V, IN 0 V | §6.1 p.7; §6.5 p.9-10 |
| 1 | EN/UVLO | analog_in | in | -0.3 to 6.5 V abs max; 5 V recommended max | UVLO rising 1.183/1.20/1.223 V, falling 1.076/1.09/1.116 V; below VSD(F) 0.45 min / 0.74 typ V the part enters shutdown and latched faults clear; leakage ±0.1 µA. Do not leave floating. A pull-up from an input that can reverse wants 350 kΩ or more | §5 Table 5-1 p.5; §6.1 p.7; §6.3 p.8 note 2; §6.5 p.9 |
| 2 | OVLO | analog_in | in | -0.3 to 6.5 V abs max | rising 1.183/1.20/1.223 V turns the output off in 1.2 µs, falling 1.076/1.09/1.116 V; leakage ±0.1 µA for 0.5-1.5 V. Also an active-low enable: tied to GND the part runs with no overvoltage lockout. Do not leave floating | §5 Table 5-1 p.5; §6.1 p.7; §6.5 p.9; §6.6 p.11 |
| 3 | AUXOFF | logic_od | out | -0.3 to 6.5 V abs max; 5 V recommended max | open drain, high-Z once the input is valid and inrush is done; 0.9 µA typ / 3 µA max leakage asserted. Unused here: leave open | §5 Table 5-1 p.5; §6.1 p.7; §6.5 p.10 |
| 4 | FLT | logic_od | out | -0.3 to 6.5 V abs max; 5 V recommended max | active-low open drain, 12.3 Ω pull-down typ, ±1 µA leakage. Low on thermal shutdown, on persistent overcurrent once ITIMER expires, on reverse current (OUT - IN past VREVTH), on an open or shorted ILM pin; high on UVLO, reverse input and OVLO | §5 Table 5-1 p.5; §6.1 p.7; §6.5 p.10; Table 7-3 p.38 |
| 7 | DVDT | analog_out | out | internally limited | capacitor to GND sets the output slew: CdVdt (pF) = 2000 / SR (V/ms), Eq.4; open is the fastest (12.14 V/ms at 2.7 V, 28.1 V/ms at 12 V); 100 Ω in series above 10 nF; charge current 0.81/2.21/3.82 µA | §6.1 p.7; §6.5 p.11; §6.7 p.11; §7.3.5.1 p.29-30 |
| 8 | GND | ground | - | 0 V reference | ground for all internal circuits; connect to system GND | §5 Table 5-1 p.5 |
| 9 | ILM | analog_out | out | internally limited; 549 to 6650 Ω to GND | RILM = 3334 / ILIM, Eq.7; 6.65 kΩ gives 0.425/0.500/0.575 A. Scalable fast trip at 2 x ILIM (500 ns), fixed fast trip 22.2 A; foldback below 1.9 V on OUT. Pin voltage is a load monitor, 165/182/200 µA per A into RILM. Do not leave floating | §6.3 p.8; §6.5 p.9-10; §7.3.5.3 p.32 |
| 10 | ITIMER | analog_out | out | internally limited | capacitor to GND sets the overcurrent blanking time, tITIMER = ΔVITIMER x C / IITIMER (Eq.8); open gives the fastest current-limit response; internal 15 kΩ pull-up to 2.57 V, 1.8 µA discharge | §5 Table 5-1 p.6; §6.5 p.10; §7.3.5.3 p.32 |

Thermal shutdown 154 C rising, 10 C hysteresis (§6.5 p.10). RθJA 41.7 C/W on a 4-layer board with 8
thermal vias, 74.5 C/W without (§6.4 p.8).

TI recommends, for an output that runs down a cable: a Schottky from OUT to ground for the negative
kick when a short is interrupted, and at least 1 µF of low-ESR capacitance at OUT (§8.3.1 p.60-61).
