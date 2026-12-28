# TPS7B6933DBVR — 150 mA LDO, 40 V input, 3.3 V fixed (SOT-23-5, DBV)

- datasheet: datasheet.pdf — Texas Instruments SLVSDI2, April 2016 (TPS7B6933, TPS7B6950; the non-automotive part)
- package: TSOT-23-5 as JLC names the footprint it files (the same five lands); TI's DBV (SOT-23), 5-pin; pin numbers from the DBV pin drawing and the Pin Functions table, column SOT-23, §5 p.3
- supply pin: 1 (IN)
- extracted: 2026-12-27, by Claude from the datasheet; not measured.

Recommended operating conditions (§6.3, p.4): VI 4 to 40 V; VO 0 to 5.5 V; CO 2.2 to 100 µF
effective; ESR of CO 0.001 to 2 Ω at 10 kHz; TA -40 to 105 °C. Absolute maximum (§6.1, p.4): IN
-0.3 to 45 V (withstands 45 V for 200 ms, note 3); OUT -0.3 to 7 V; TJ -40 to 125 °C; Tstg -65
to 150 °C. ESD HBM ±2000 V, CDM ±500 V (§6.2, p.4). RθJA 210.4 °C/W in DBV (§6.4, p.4).
Electrical characteristics (§6.5, p.5) at VIN 14 V over TJ -40 to 125 °C: output ±3 % for VI 5 to
40 V, IO 1 to 150 mA; dropout 799 mV max at 50 mA, 800 mV max at 100 mA; IQ 15 µA typ, 25 µA max
at IO 0.2 mA; UVLO on 3.65 V min rising, off 3 V max falling; thermal shutdown 175 °C typ,
25 °C hysteresis. Below 4 V the device may still run; no minimum UVLO is specified (§7.4.1, p.10).
This part has no enable pin. The automotive twin TPS7B6933QDBVRQ1 has its own sheet (SLVSCJ7)
with different temperature limits; nothing here is taken from it.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | IN | power_in | in | -0.3 to 45 V abs max; 4 to 40 V recommended operating | The 45 V is for 200 ms at most. Input power supply, and the pin a symbolic VIN resolves against. High-voltage tolerant. A decoupling capacitor above 0.1 µF near the pin, rated above the maximum input voltage (10 µF in the typical circuit). UVLO: on at 3.65 V min rising, off at 3 V max falling | §5 p.3; §6.1 p.4; §6.3 p.4; §6.5 p.5; §7.3.1 p.9; §8.2.2.1 p.12 |
| 2 | NC | nc | - | no internal connection | Not connected pin | §5 p.3 |
| 3 | GND | ground | - | reference for every voltage | Ground reference; tied with pin 4 | §5 p.3 |
| 4 | GND | ground | - | reference for every voltage | Ground reference; tied with pin 3 | §5 p.3 |
| 5 | OUT | power_out | out | -0.3 to 7 V abs max | Regulated 3.3 V ±3 % (VI 5 to 40 V, IO 1 to 150 mA, TJ -40 to 125 °C). Output current 0 to 150 mA; current limit 150 mA min, 500 mA max (OUT short to ground). Soft start at power-up; in dropout the output tracks VI minus the drop. Driven by the regulator, never fed from outside. Needs 2.2 to 100 µF effective, ESR 1 mΩ to 2 Ω, low-ESR ceramic X5R or X7R recommended (4.7 µF in the typical circuit) | §5 p.3; §6.1 p.4; §6.3 p.4; §6.5 p.5; §7.3.2-7.3.3 p.9; §8.2 p.11 |
