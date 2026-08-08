# LM35DZ/NOPB — precision centigrade temperature sensor, analog output

- datasheet: datasheet.pdf — TI SNIS159H, revised December 2017
- package: TO-92 (LP), 3-pin, bottom view
- supply pin: 1 (+VS)
- extracted: 2026-08-04

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | +VS | power_in | in | -0.2 V to 35 V abs max; 4 V to 30 V recommended | this board runs it from +12 V — well inside both ranges | §6.1 p.4; §6.3 p.4 |
| 2 | VOUT | analog_out | out | -1 V to 6 V abs max; swings ~0 mV to ~1.5 V, linear at 10 mV/°C over 0°C to 150°C (needs a negative supply or pull-down resistor to go below 0 mV for negative °C) | calibrated directly in °C (no large Kelvin offset); low-Z output, 0.1 Ω @ 1 mA load | §5 p.3 (LP pinout); §3 p.1 (Description, Fig. "Basic Centigrade Temperature Sensor"); §6.1 p.4 |
| 3 | GND | ground | in | 0 V reference | connect to power-supply negative terminal | §5 p.3 |

Notes: LP (TO-92) package, bottom view, left-to-right order is +VS, VOUT, GND
(pins 1, 2, 3) — confirmed against the Pin Functions table (TO92 column:
+VS=1, VOUT=2, GND=3). This pin ORDER is different from the LM35DT (TO-220)
package — see LM35DT_NOPB/pins.md. Do not assume the two packages share a
pinout; same die, different pin order.
