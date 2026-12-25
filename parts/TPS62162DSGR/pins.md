# TPS62162DSGR — 3 V to 17 V input, 1 A synchronous buck converter, fixed 3.3 V output

- datasheet: datasheet.pdf — Texas Instruments SLVSAM2E, November 2011, revised May 2017 (TPS62160, TPS62161,
  TPS62162, TPS62163)
- package: WSON-8 (DSG), 2 mm x 2 mm, exposed thermal pad (pad 9)
- supply pin: 2 (VIN)
- extracted: 2026-12-25

Output voltage: **fixed 3.3 V** (§5 Device Voltage Options p.4; TPS62160 is the adjustable one). The internal
divider is included in the accuracy: ±3 % in PWM mode, -3.5 % to +4 % in power-save mode with 22 µF out (§7.5 p.6).
Three external parts: 10 µF in, 2.2 µH, 22 µF out (§8.1 p.8, Table 2 p.14, §9.2.2.5 p.15-16). Table 2's proven
combinations: 2.2 µH with 10, 22 (standard), 47 or 100 µF; 3.3 µH with 10 to 100 µF; 1 µH and 4.7 µH have none.
PWM at about 2.25 MHz while the load is above half the inductor's ripple current; below that, power-save mode, the
frequency falling linearly with the load (§8.4.2, §8.4.3 p.11). Soft start: switching after about 50 µs, then
about 25 mV/µs (§8.4.1 p.11). UVLO 2.7 V typ falling, 180 mV hysteresis (§7.5 p.6).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | PGND | ground | - | 0 V | Power ground | §6 Pin Functions p.4 |
| 2 | VIN | power_in | in | Abs max -0.3 V to 20 V; recommended 3 V to 17 V | Input capacitor 10 µF between VIN and PGND at the pins | §7.1, §7.3 p.5; §9.2.2.5.2 p.16 |
| 3 | EN | logic_in | in | Abs max -0.3 V to VIN + 0.3 V; high above 0.9 V, low below 0.3 V; leakage 1 µA max at EN = VIN | High enables; about 400 kΩ pulls it down inside while low | §7.1 p.5; §7.5 p.6; §8.3.1 p.9 |
| 4 | AGND | ground | - | 0 V | Analog ground | §6 Pin Functions p.4 |
| 5 | FB | analog_in | in | Abs max -0.3 V to 7 V | Fixed versions: pulled down inside, may float; connecting it to AGND is recommended | §6 Pin Functions p.4; §9.2.2.2 p.14 |
| 6 | VOS | analog_in | in | Abs max -0.3 V to 7 V | Output voltage sense: to the output at the output capacitor | §6 Pin Functions p.4; §7.1 p.5 |
| 7 | SW | power_out | out | Abs max -0.3 V to VIN + 0.3 V DC; -2 V to 24.5 V for under 10 ns while switching | Switch node; the inductor goes from here to the output capacitor. High-side current limit 1.45 / 1.95 / 2.45 A at VIN 12 V, 25 °C | §6 Pin Functions p.4; §7.1 p.5; §7.5 p.6 |
| 8 | PG | logic_od | out | Abs max -0.3 V to 7 V; sinks 2 mA at 0.3 V max; 10 mA abs max | Open drain, high impedance when the output is in regulation or the device is off. Unused: to GND, or left floating | §6 Pin Functions p.4; §7.1 p.5; §8.3.3 p.10 |
| 9 | EP | ground | - | 0 V | Exposed thermal pad: must be connected to AGND and soldered | §6 Pin Functions p.4 |
