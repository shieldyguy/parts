# TMP235A4DBZR — analog temperature sensor, 10 mV/°C, 500 mV at 0 °C, 2.3 V to 5.5 V

- datasheet: datasheet.pdf — Texas Instruments SBOS857E, September 2017, revised May 2019 (TMP235, TMP236)
- package: SOT-23 (DBZ), 3 pins
- supply pin: 1 (VDD)
- extracted: 2026-12-25

Output: 500 mV at 0 °C, 10 mV/°C, -40 °C to +150 °C: 100 mV at -40 °C, 750 mV at 25 °C, 2.0 V at 150 °C
(§6.5 p.5; Table 3 p.9). Accuracy, A4 grade: ±1 °C typ at 25 °C, ±2 °C over 0 to 70 °C, ±4 °C over -40 to
125 °C, ±5 °C over -40 to 150 °C (§6.5 p.5). Supply current 9 µA typ at 25 °C, 14.5 µA max to 125 °C (§6.5 p.5).
Bypassing the supply is strongly recommended (§9 p.12). Into an ADC the total load is held to 1000 pF; a 680 pF
filter capacitor at the ADC pin is the datasheet's usual value (§8.2.1.1 p.11).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | VDD | power_in | in | Abs max 6 V; recommended 2.3 V to 5.5 V | Supply; 0.1 µF bypass | §5 Pin Functions p.3; §6.1, §6.3 p.4; §9 p.12 |
| 2 | VOUT | analog_out | out | 0.1 V to 2.0 V over -40 to 150 °C; abs max -0.3 V to VDD + 0.3 V; drives 500 µA max, 1000 pF max | Voltage proportional to temperature: 500 mV + 10 mV/°C | §5 Pin Functions p.3; §6.1 p.4; §6.5 p.5 |
| 3 | GND | ground | - | 0 V | Ground | §5 Pin Functions p.3 |
