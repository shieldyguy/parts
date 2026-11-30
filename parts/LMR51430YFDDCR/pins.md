# LMR51430YFDDCR — TI 4.5 to 36 V, 3 A synchronous buck converter, 1.1 MHz, forced PWM, SOT-23-6

- datasheet: datasheet.pdf — TI LMR51430, SLUSEF4A, June 2022, revised November 2022
- package: SOT-23-6 thin (DDC), 0.95 mm pitch (Figure 6-1 p.3). No exposed pad: the GND pin is the
  heat path.
- supply pin: 3 (VIN)
- extracted: 2026-11-30

Drafted by Claude from the datasheet, 2026-11-30; Chris to ratify.

Variant decode (Device Comparison Table p.3): Y = 1.1 MHz (X is 500 kHz), F = forced PWM (no F is
PFM at light load). Every voltage in the table is against the chip's own GND pin. Wired as an
inverting buck-boost (GND pin on the negative output, inductor from SW to system ground) the chip
stands VIN plus the output's magnitude from VIN to GND, and that sum is what the 36 V and 38 V
figures limit; the datasheet does not describe that connection or its loop.
Compensation and the 4 ms soft start are internal. VOUT = 0.6 V x (1 + RFBT/RFBB), RFBT 10 k to
100 k recommended (p.11); Table 9-2 p.16 for 1.1 MHz at 12 V: 6.8 µH, 3 x 10 µF, 100 k / 5.23 k.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | GND | ground | - | 0 V | power ground and the source of the low-side FET; the ground side of CIN and COUT, the path to CIN as short as possible | Table 6-1 p.3 |
| 2 | SW | power_out | out | -0.3 to 38 V abs max | switch node: 0 V to VIN. -3 V allowed for transients under 20 ns; no positive allowance above 38 V. High side 120 mΩ, low side 70 mΩ typ at 25 C. Peak limit 3.67/4.76/6.68 A, valley limit 2.75/3.5/4.2 A, negative limit -1.6 A typ (forced PWM); hiccup, 135 ms off, when FB falls under 0.24 V. Minimum on time 70 ns, minimum off time 150 ns, dead time 6.5 ns | Table 6-1 p.3; §7.1 p.4; §7.5 p.5-6; §7.6 p.6; p.14 |
| 3 | VIN | power_in | in | -0.3 to 38 V abs max; 4.5 to 36 V operating | input to the bias regulator and the high-side FET. UVLO rising 3.89 V typ / 4.5 max, falling 3.35 min / 3.58 typ. Shutdown 3 µA typ, 15 µA max. Input capacitors directly from this pin to GND | Table 6-1 p.3; §7.1, §7.3 p.4; §7.5 p.5 |
| 4 | FB | analog_in | in | -0.3 to 5.5 V abs max; 0 to 4.5 V operating | regulates to 0.591/0.6/0.609 V; leakage 0.8 nA typ, 50 nA max. Never short to ground during operation | Table 6-1 p.3; §7.1, §7.3 p.4; §7.5 p.5 |
| 5 | EN | analog_in | in | -0.3 V to VIN + 0.3 V abs max; 0 V to VIN operating | precision enable: rising 1.1/1.227/1.36 V, falling 0.95/1.08/1.22 V. May be tied to VIN; must not exceed VIN by more than 0.3 V; floating is disabled. Sources 10 nA typ once enabled | Table 6-1 p.3; §7.1, §7.3 p.4 note 2; §7.5 p.5 |
| 6 | CB | power_out | out | -0.3 to 43.5 V abs max | bootstrap for the high-side driver: 100 nF to SW. CB to SW -0.3 to 5.5 V abs max | Table 6-1 p.3; §7.1 p.4; p.19 |

Switching frequency 0.95/1.1/1.25 MHz; soft start 3.2/4.0/5.4 ms (§7.5 p.5). Junction -40 to 150 C;
thermal shutdown 163 C, recovery 141 C (§7.5, §7.6 p.6). RθJA 107.8 C/W on the JEDEC board, about
80 C/W on a two-layer board by the datasheet's own remark (§7.4 p.5). ESD 1 kV HBM, 500 V CDM (§7.2 p.4).
The output must never be allowed below 0 V against the GND pin (§7.3 note 3 p.4).
