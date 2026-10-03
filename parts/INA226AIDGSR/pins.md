# INA226AIDGSR — TI bidirectional current and power monitor, 16-bit, I2C, VSSOP-10

- datasheet: datasheet.pdf — TI SBOS547C, June 2011, revised August 2026
- package: MSOP-10_L3.0-W3.0-P0.50-LS5.0-BL (VSSOP-10, DGS, 0.5 mm pitch)
- supply pin: 6 (VS), 2.7 to 5.5 V; GND pin 7
- extracted: 2026-10-03

Drafted by Claude from the datasheet, 2026-10-03; Chris to ratify against it.

The sense pins float with the shunt: IN+ and IN- take 0 to 36 V common mode, independent
of VS, and the chip measures the difference to +-81.92 mV full scale at 2.5 uV per LSB.
VBUS reads the bus to 36 V at 1.25 mV per LSB. All three are 40 V absolute maximum, so a
36 V rail with surge wants its own clamp. The input bias current is about 10 uA per sense
pin, which makes a series filter resistor read as shunt offset: 10 ohm costs 100 uV, so the
datasheet asks for a filter only on a noisy shunt. Supply current 330 uA typical, 2 uA
powered down. Sixteen I2C addresses from A0 and A1 each tied to GND, VS, SDA or SCL.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | A1 | logic_in | in | -0.3 V to 6 V | address strap, tied directly to GND, VS, SDA or SCL, never through a resistor; about 33 uA when high | SBOS547 absolute maximum ratings, address table |
| 2 | A0 | logic_in | in | -0.3 V to 6 V | as A1 | SBOS547 absolute maximum ratings, address table |
| 3 | ALERT | logic_od | out | 0 V to 6 V | open drain: alert on a limit, or conversion ready; sinks 3 mA at VOL 0.4 V; pull up 10 k | SBOS547 electrical characteristics, pin functions |
| 4 | SDA | logic_io | inout | -0.3 V to 6 V | open drain I2C data; sinks 3 mA at VOL 0.4 V; pull-up outside | SBOS547 absolute maximum ratings, electrical characteristics |
| 5 | SCL | logic_in | in | -0.3 V to 6 V | I2C clock, to 2.94 MHz high-speed mode | SBOS547 absolute maximum ratings |
| 6 | VS | power_in | in | 2.7 V to 5.5 V | 6 V absolute maximum; 330 uA typical; 100 nF within 5 mm | SBOS547 recommended operating conditions, absolute maximum ratings |
| 7 | GND | ground | - | 0 V | | SBOS547 pin functions |
| 8 | VBUS | analog_in | in | 0 V to 36 V | -0.3 to 40 V absolute maximum; bus voltage sense, 1.25 mV per LSB; usually tied to the IN+ net | SBOS547 absolute maximum ratings, electrical characteristics |
| 9 | IN- | analog_in | in | 0 V to 36 V | common mode; -0.3 to 40 V absolute maximum; 10 uA bias; shunt load side; (IN+ - IN-) +-81.92 mV full scale, 2.5 uV per LSB | SBOS547 absolute maximum ratings, electrical characteristics |
| 10 | IN+ | analog_in | in | 0 V to 36 V | as IN-; shunt supply side | SBOS547 absolute maximum ratings, electrical characteristics |

Not filed with this part: the calibration register arithmetic and the conversion-time table;
the datasheet has them.
