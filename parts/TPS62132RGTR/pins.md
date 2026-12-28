# TPS62132RGTR — 3 V to 17 V input, 3 A synchronous buck converter, fixed 3.3 V output

- datasheet: datasheet.pdf — Texas Instruments SLVSAG7F, November 2011, revised November 2021 (TPS62130,
  TPS62130A, TPS62131, TPS62132, TPS62133)
- package: VQFN-16 (RGT), 3 mm x 3 mm, exposed thermal pad (pad 17)
- supply pins: 10 (AVIN), 11 and 12 (PVIN), the same source
- extracted: 2026-12-25

Output voltage: **fixed 3.3 V** (§5 Device Comparison Table p.3; TPS62130 is the adjustable one). Accuracy with
the internal divider included: ±1.8 % in PWM mode over -40 to 125 °C junction (785.6 to 814.4 mV on 800 mV),
-1.5 % / +1.6 % over -10 to 85 °C, -2.3 % / +2.8 % in power-save mode with 22 µF out (§7.5 p.5, note 4).
Three external parts: 10 µF in, 2.2 µH, 22 µF out (§9.2.2.2 p.14-16). Table 9-2's proven combinations: 2.2 µH with
10, 22 (standard), 47, 100 or 200 µF; 1 µH with 22 to 200 µF; 3.3 µH with 10 to 100 µF; 0.47 µH and 4.7 µH have none.
PWM at about 2.5 MHz (FSW low) while the load is above half the inductor's ripple current; below that, power-save
mode, the frequency falling linearly with the load (§8.4.1, §8.4.2 p.11). High-side current limit 3.6 / 4.2 / 4.9 A
at VIN 12 V, 25 °C; 1.6 A typ while the output is under 0.5 V (§7.5 p.5; §8.4.4 p.12). UVLO 2.7 V typ falling,
200 mV hysteresis (§7.5 p.5).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1, 2, 3 | SW | power_out | out | Abs max -0.3 V to VIN + 0.3 V | Switch node; the inductor goes from here to the output capacitor | Table 6-1 p.3; §7.1 p.4 |
| 4 | PG | logic_od | out | Abs max -0.3 V to 7 V; sinks 2 mA at 0.3 V max; 10 mA abs max | Open drain, high impedance when the output is in regulation or the device is off. Unused: to GND, or left floating | Table 6-1 p.3; §7.1 p.4; §8.3.3 p.10 |
| 5 | FB | analog_in | in | Abs max -0.3 V to 7 V | Fixed versions: connecting it to AGND is recommended | Table 6-1 p.3; §7.1 p.4 |
| 6 | AGND | ground | - | 0 V | Analog ground: to the thermal pad and the ground plane | Table 6-1 p.3 |
| 7 | FSW | logic_in | in | Abs max -0.3 V to 7 V; high above 0.9 V, low below 0.3 V | Low: about 2.5 MHz. High (to VOUT or PG, never VIN): about 1.25 MHz. About 400 kΩ pulls it low inside | Table 6-1 p.3; §7.1 p.4; §7.5 p.5; §8.3.5 p.10 |
| 8 | DEF | logic_in | in | Abs max -0.3 V to 7 V; high above 0.9 V, low below 0.3 V | Low: nominal output. High: nominal + 5 %. About 400 kΩ pulls it low inside | Table 6-1 p.3; §7.1 p.4; §8.3.4 p.10 |
| 9 | SS/TR | analog_in | in | Abs max -0.3 V to VIN + 0.3 V; sources 2.5 µA typ | A capacitor to AGND sets the output's rise; unconnected is the fastest start | Table 6-1 p.3; §7.1 p.4; §7.5 p.5; §8.3.2 p.9 |
| 10 | AVIN | power_in | in | Abs max -0.3 V to 20 V; recommended 3 V to 17 V | Supply of the control circuit: the same source as PVIN | Table 6-1 p.3; §7.1, §7.3 p.4 |
| 11, 12 | PVIN | power_in | in | Abs max -0.3 V to 20 V; recommended 3 V to 17 V | Supply of the power stage; input capacitor 10 µF to PGND at the pins | Table 6-1 p.3; §7.1, §7.3 p.4; §9.2.2.2.2.2 p.15 |
| 13 | EN | logic_in | in | Abs max -0.3 V to VIN + 0.3 V; high above 0.9 V, low below 0.3 V; leakage 1 µA max at EN = VIN | High enables; pulled low inside while floating | Table 6-1 p.3; §7.1 p.4; §7.5 p.5 |
| 14 | VOS | analog_in | in | Abs max -0.3 V to 7 V | Output voltage sense: to the output at the output capacitor | Table 6-1 p.3; §7.1 p.4 |
| 15, 16 | PGND | ground | - | 0 V | Power ground: to the thermal pad and the ground plane | Table 6-1 p.3 |
| 17 | EP | ground | - | 0 V | Exposed thermal pad: to AGND, PGND and the ground plane; must be soldered | Table 6-1 p.3 |
