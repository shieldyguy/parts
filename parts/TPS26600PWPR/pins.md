# TPS26600PWPR — TI 60 V, 2.23 A industrial eFuse with integrated reverse input polarity protection, HTSSOP-16

- datasheet: datasheet.pdf — TI TPS2660x, SLVSDG2G, July 2016, revised December 2019
- package: PWP, HTSSOP-16 with PowerPAD (pin table p.4-5). The filed symbol numbers the PowerPAD 17.
- supply pin: 1,2 (IN)
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Variant (Device Comparison Table p.4): TPS26600 has the adjustable overvoltage cut-off on OVP and, with
MODE open, an electronic circuit breaker with auto-retry. TPS26601 latches instead; TPS26602 replaces
the OVP input with a fixed 38 V clamp.

RTN is the reference for every control pin (UVLO, OVP, ILIM, dVdT, IMON, MODE, SHDN, FLT) and sits
behind an internal reverse-polarity block from GND. Their external resistors and capacitors return to
RTN, not GND; tying RTN to GND defeats the reverse protection and the part is destroyed by the next
reversed supply (§9.3.5.5 p.26). Every pin limit below that the datasheet gives "to RTN" is marked so
in Notes.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | IN | power_in | in | -60 to 62 V abs max; 4.2 to 60 V operating | -70 to 70 V for 10 ms at 25 C; POR rising 3.9/4.0/4.1 V with 250-300 mV hysteresis; IQ 300 µA typ enabled, 20 µA in shutdown; 66 µA max drawn at IN -60 V; falling slew 20 V/µs max; 0.1 µF minimum at IN | §7.1 p.6; §7.3 p.6; §7.5 p.7 |
| 15,16 | OUT | power_out | out | 0 to IN; -0.3 to 62 V abs max | limit referred to RTN. RON 150 mΩ typ (140-160 at 25 C), 210 mΩ at 85 C, 80-250 mΩ over -40 to 125 C. Reverse comparator turns the FETs off when IN - OUT falls below -5 to -15 mV (1.5 µs at 100 mV overdrive) and back on above 85-110 mV; 0.1 µF minimum at OUT | §7.1 p.6; §7.3 p.6; §7.5 p.8; §7.6 p.9 |
| 3 | UVLO | analog_in | in | -0.3 to 62 V abs max | limit referred to RTN. Rising 1.175/1.19/1.225 V, falling 1.08/1.1/1.125 V; leakage ±100 nA. Below 0.18-0.24 V the factory 14.25-15.75 V undervoltage level applies; must not float — tie to IN when unused | §7.1 p.6; §7.5 p.7; §9.3.1 p.19 |
| 5 | OVP | analog_in | in | -0.3 to 5 V abs max; 0 to 4 V recommended | limit referred to RTN. Rising 1.17/1.19/1.225 V, falling 1.085/1.1/1.125 V; leakage ±100 nA at 0-4 V; turns the FETs off 6 µs after crossing; output back 200 µs after it falls. Tied to RTN it selects the factory 31-34 V cut-off. A divider set low (a 5 V input) puts this pin past 5 V once IN passes about 23 V: clamp it | §7.1 p.6; §7.3 p.6; §7.5 p.7; §7.6 p.9 |
| 6 | MODE | analog_in | in | -0.3 to 5 V abs max | limit referred to RTN. Open: circuit breaker, auto-retry after 540 ms (TPS26600); shorted to RTN: active current limit, auto-retry 512 ms after thermal shutdown; 402 kΩ to RTN: active current limit, latch-off | §7.1 p.6; §7.5 p.8; Table 1 p.21-22 |
| 7 | SHDN | logic_in | in | -0.3 to 62 V abs max | limit referred to RTN. Internal pull-up, open-circuit 2.0/2.7/3.4 V at 0.1 µA, so an open pin runs the part. Below 0.55/0.76/0.94 V: low-current shutdown, which also clears a latch; the driver must sink 10 µA at 0.4 V | §7.1 p.6; §7.5 p.7; §9.3.5.7 p.26 |
| 8 | RTN | ground | - | -60 to 0.3 V abs max with respect to GND | control reference, joined to the PowerPAD; never tied to GND | §6 pin table p.5; §7.1 p.6; §9.3.5.5 p.26 |
| 9 | GND | ground | - | 0 V system reference | | §6 pin table p.4 |
| 10 | IMON | analog_out | out | -0.3 to 5 V abs max | limit referred to RTN. Sources 72/78.28/85 µA per A of load into a resistor to RTN; 100 kΩ in series to an ADC keeps a reversed input off the ADC's clamps; leave open when unused | §7.1 p.6; §7.5 p.8; §9.3.5.5 p.26 |
| 11 | ILIM | analog_out | out | -0.3 to 5 V abs max; 5.36 to 120 kΩ to RTN | limit referred to RTN. IOL = 12 / RILIM(kΩ), Eq.3: 0.95-1.05 A at 12 kΩ, 1.425-1.575 A at 8 kΩ, 2.11-2.35 A at 5.36 kΩ. Circuit-breaker threshold ICB = 12 / RILIM + 0.03 A (Eq.4); fast trip at 1.87 x IOL + 0.015 A, 250 ns; open pin 0.055 A, shorted pin 0.095 A | §7.1 p.6; §7.3 p.6; §7.5 p.7-8; §9.3.5 p.22-23 |
| 12 | dVdT | analog_out | out | -0.3 to 5 V abs max; 10 nF minimum when fitted | limit referred to RTN. Charge 4 to 5.5 µA, gain to OUT 23.75-25.5; open gives 23.9 V in 1.6 ms; ramp time 0 to IN = 8000 x IN x CdVdT (Eq.2); turn-on delay 250 µs + 14.5 µs per nF | §7.1 p.6; §7.3 p.6; §7.5 p.7-8; §7.6 p.9; §9.3.4 p.21 |
| 14 | FLT | logic_od | out | -0.3 to 62 V abs max | limit referred to RTN. Active-low open drain, 40/85/160 Ω pull-down, 10 mA max sink, ±200 nA leakage. Asserts on UVLO, OVP, circuit-breaker timeout (4 ms), 875 µs into active current limit, thermal shutdown, reverse current (45 µs) | §7.1 p.6; §7.5 p.8; §7.6 p.9 |
| 4,13 | NC | nc | - | no internal connection | | §6 pin table p.4 |
| 17 | EP | passive | - | same node as RTN | the PowerPAD: connect to the RTN copper with several vias for heat, and never as RTN's only connection | §6 pin table p.5 |

Thermal shutdown 157 C, 10 C hysteresis (§7.5 p.8); RθJA 38.6 C/W for this package (§7.4 p.6). ESD
1 kV HBM, 250 V CDM (§7.2 p.6): an exposed input needs its own clamp.
