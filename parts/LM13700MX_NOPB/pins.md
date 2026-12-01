# LM13700MX/NOPB — TI dual operational transconductance amplifier with linearising diodes and Darlington buffers

- datasheet: datasheet.pdf — Texas Instruments LM13700, SNOSBW2F, November 1999, revised November 2015
- package: D, 16-pin SOIC — matches the filed footprint
- supply pin: 11 (V+)
- extracted: 2026-12-01

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | Amp bias input, amplifier 1 | analog_in | in | V- to V+ | 2 mA abs max into the pin. A current input: the amplifier's gm is set by this current (9600 uS typ at 500 uA, 6700 to 13000). Electrical figures are given at 500 uA and 5 uA. The pin sits two diode drops above V- (the mirror of figure 16) | p.3; 6.1 p.4; 6.4 p.5; 7.3 p.9 |
| 2 | Diode bias, amplifier 1 | analog_in | in | V- to V+ | 2 mA abs max into the pin. Current into the two linearising diodes; open when unused. With the diodes on, the input signal current must stay under half this current | p.3; 6.1 p.4; 7.3.1 p.10 |
| 3 | Input+, amplifier 1 | analog_in | in | V- to V+ abs max (DC input voltage); ±5 V differential abs max | common-mode range ±12 V min at ±15 V supplies; bias current 0.4 uA typ, 5 max (8 over temperature) at 500 uA; offset 0.4 mV typ, 4 max (5 with the diodes at 500 uA); input resistance 10 k min, 26 k typ | 6.1 p.4; 6.4 p.5 |
| 4 | Input-, amplifier 1 | analog_in | in | as pin 3 | | 6.1 p.4; 6.4 p.5 |
| 5 | Output, amplifier 1 | analog_out | out | -12 V to 12 V min at ±15 V supplies, no load (14.2 / -14.4 typ) | a current output: peak 500 uA typ at 500 uA bias (350 to 650). May be shorted to ground continuously | 6.1 p.4; 6.4 p.5; 7.3 p.9 |
| 6 | V- | power_in | in | -4.75 V to -16 V with a split supply; 36 V abs max across the supplies | 2.6 mA typ for both channels at 500 uA bias | 6.1, 6.2 p.4; 6.4 p.5 |
| 7 | Buffer input, amplifier 1 | analog_in | in | V- to V+ | base of the Darlington: 0.5 uA typ, 2 uA max, measured with 5 k from the buffer output to V- and 500 uA amplifier bias. The table's test condition has unused buffers' inputs grounded and outputs open | 6.4 p.5 (header and note 1) |
| 8 | Buffer output, amplifier 1 | analog_out | out | 10 V min peak at ±15 V supplies | 20 mA abs max. An emitter (two VBE under the input): sources only, needs a load to pull it down. Keep its current inside the package dissipation | 6.1 p.4 (note 2); 6.4 p.5; 7.4.1 p.10 |
| 9 | Buffer output, amplifier 2 | analog_out | out | as pin 8 | | as pin 8 |
| 10 | Buffer input, amplifier 2 | analog_in | in | as pin 7 | | as pin 7 |
| 11 | V+ | power_in | in | 4.75 V to 16 V with a split supply (9.5 to 32 V single) | | 6.2 p.4 |
| 12 | Output, amplifier 2 | analog_out | out | as pin 5 | | as pin 5 |
| 13 | Input-, amplifier 2 | analog_in | in | as pin 3 | | as pin 3 |
| 14 | Input+, amplifier 2 | analog_in | in | as pin 3 | | as pin 3 |
| 15 | Diode bias, amplifier 2 | analog_in | in | as pin 2 | | as pin 2 |
| 16 | Amp bias input, amplifier 2 | analog_in | in | as pin 1 | | as pin 1 |

Other figures: dissipation 570 mW abs max at 25 C is given for the DIP only; the SOIC's thermal resistance is 83 C/W (6.3) and note 3 gives 110 C/W to a 150 C junction. Operating 0 to 70 C. Slew 50 V/us, open-loop bandwidth 2 MHz, crosstalk 100 dB. Not in the datasheet: a current limit for an input taken past a supply rail, what to do with an unused buffer beyond the test condition quoted on pin 7.
