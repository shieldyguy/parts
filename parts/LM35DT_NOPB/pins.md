# LM35DT/NOPB — precision centigrade temperature sensor, analog output

- datasheet: datasheet.pdf — TI SNIS159H, revised December 2017
- package: TO-220 (NEB), 3-pin, top view
- supply pin: 1 (+VS)
- extracted: 2026-08-04

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | +VS | power_in | in | -0.2 V to 35 V abs max; 4 V to 30 V recommended | this board runs it from +12 V — well inside both ranges | §6.1 p.4; §6.3 p.4 |
| 2 | GND | ground | in | 0 V reference | connect to power-supply negative terminal; tab is also tied to GND | §5 p.3 |
| 3 | VOUT | analog_out | out | -1 V to 6 V abs max; swings ~0 mV to ~1.5 V, linear at 10 mV/°C over 0°C to 150°C (needs a negative supply or pull-down resistor to go below 0 mV for negative °C) | calibrated directly in °C (no large Kelvin offset); low-Z output, 0.1 Ω @ 1 mA load | §5 p.3 (NEB pinout); §3 p.1 (Description, Fig. "Basic Centigrade Temperature Sensor"); §6.1 p.4 |

Notes: NEB (TO-220) package, top view, left-to-right order is +VS, GND, VOUT
(pins 1, 2, 3) — confirmed against the Pin Functions table (TO220 column:
+VS=1, GND=2, VOUT=3). This pin ORDER is different from the LM35DZ (TO-92)
package — see LM35DZ_NOPB/pins.md: pins 2 and 3 (VOUT and GND) are swapped
between the two packages. Same die, different pin order — do not copy one
package's pinout onto the other. Datasheet also notes the LM35DT pinout
differs from the discontinued LM35DP (§5 p.3 pinout textnote).
