# ADS1115IDGSR — TI 16-bit delta-sigma ADC, 4 single-ended / 2 differential inputs, PGA, I2C, VSSOP-10

- datasheet: datasheet.pdf — TI SBAS444E, May 2009, revised December 2024
- package: MSOP-10_L3.0-W3.0-P0.50-LS5.0-BL (VSSOP-10, DGS, 0.5 mm pitch)
- supply pin: 8 (VDD), 2.0 to 5.5 V; GND pin 3
- extracted: 2026-10-03

Drafted by Claude from the datasheet, 2026-10-03; Chris to ratify against it.

A single supply holds the whole envelope: every analog input lives between GND - 0.3 V
and VDD + 0.3 V whatever the PGA range says, so the +-6.144 V full scale on a 3.3 V part
reads only to VDD. PGA ranges +-6.144, 4.096, 2.048, 1.024, 0.512, 0.256 V (LSB 187.5 uV
down to 7.8 uV); data rate 8 to 860 SPS. Supply current 150 uA typical, 300 uA max,
converting continuously; 0.5 uA powered down. I2C to 3.4 MHz; one of four addresses by
the ADDR pin.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | ADDR | logic_in | in | -0.3 V to VDD + 0.3 V | address: GND 0x48, VDD 0x49, SDA 0x4A, SCL 0x4B; sampled continuously, never left floating | SBAS444 pin functions, address table |
| 2 | ALERT/RDY | logic_od | out | 0 V to 5.5 V | open drain: comparator alert or conversion-ready pulse; sinks 3 mA at VOL 0.4 V; pull up 10 k; high-Z when the comparator is off | SBAS444 electrical characteristics, pin functions |
| 3 | GND | ground | - | 0 V | | SBAS444 pin functions |
| 4 | AIN0 | analog_in | in | -0.3 V to VDD + 0.3 V | single-ended against GND or differential with AIN1; 10 mA continuous into any pin max; input impedance 710 kohm at the 6.144 V range to 100 Mohm at 0.256 V | SBAS444 absolute maximum ratings, electrical characteristics |
| 5 | AIN1 | analog_in | in | -0.3 V to VDD + 0.3 V | as AIN0; differential partner of AIN0 or AIN3 | SBAS444 absolute maximum ratings |
| 6 | AIN2 | analog_in | in | -0.3 V to VDD + 0.3 V | as AIN0; differential with AIN3 | SBAS444 absolute maximum ratings |
| 7 | AIN3 | analog_in | in | -0.3 V to VDD + 0.3 V | as AIN0 | SBAS444 absolute maximum ratings |
| 8 | VDD | power_in | in | 2.0 V to 5.5 V | 7 V absolute maximum; 150 uA typical at 3.3 V; 100 nF close, 10 uF bulk on a long supply lead | SBAS444 recommended operating conditions, absolute maximum ratings |
| 9 | SDA | logic_io | inout | -0.3 V to 5.5 V | open drain I2C data; sinks 3 mA at VOL 0.4 V; pull-up outside the chip | SBAS444 absolute maximum ratings, electrical characteristics |
| 10 | SCL | logic_in | in | -0.3 V to 5.5 V | I2C clock, to 3.4 MHz | SBAS444 absolute maximum ratings |

Not filed with this part: the comparator thresholds and the noise table by data rate; the
datasheet has them.
