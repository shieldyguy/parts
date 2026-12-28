# SN74LVC1G74DCUR — single positive-edge D flip-flop with clear and preset, 1.65 V to 5.5 V

- datasheet: datasheet.pdf — Texas Instruments SCES794E, October 2009, revised January 2015
- package: SSOP-8_L2.0-W2.3-P0.50-LS3.1-BR, the filed name; TI's DCU (US8), 2.30 mm x 2.00 mm, 0.5 mm pitch (p.1, p.3)
- supply pin: 8 (VCC)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; pins checked against the DCU top view and the
Pin Functions table (p.3), limits against 7.1 (p.4) and 7.3 (p.5).

The filed symbol writes the inverted output and the active-low inputs as Q#, CLR#, PRE#. PRE low
sets Q high and CLR low sets Q low whatever CLK and D do; both low gives Q and Q# both high, and
that state "does not persist" when either returns high (Table 1 p.9). With both high, D goes to Q
on the rising clock edge. Ioff: the outputs are disabled with VCC at 0 V and take 5.5 V (7.5 p.6).
"All unused inputs of the device must be held at VCC or GND" (7.3 note 1, p.5).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | CLK | logic_in | in | Abs max -0.5 V to 6.5 V; operating 0 V to 5.5 V | Clock, rising edge. VIH 2 V min, VIL 0.8 V max at VCC 3 V to 3.6 V; 0.7 x VCC and 0.3 x VCC at 4.5 V to 5.5 V. Pulse width 2.7 ns min at 3.3 V. Edge rate 10 ns/V at the slowest at 3.3 V, 5 ns/V at 5 V | Pin Functions p.3; 7.1 p.4; 7.3 p.5; 7.6 p.6 |
| 2 | D | logic_in | in | Abs max -0.5 V to 6.5 V; operating 0 V to 5.5 V | Data. Setup 1.3 ns, hold 1.2 ns min at 3.3 V | Pin Functions p.3; 7.1 p.4; 7.3 p.5; 7.6 p.6 |
| 3 | Q# | logic_out | out | Swings GND to VCC; abs max -0.5 V to VCC+0.5 V when driving, 6.5 V powered off | Inverted output, push-pull. At VCC 3 V: VOH 2.4 V min at -16 mA, 2.3 V min at -24 mA; VOL 0.4 V max at 16 mA, 0.55 V max at 24 mA. +-50 mA abs max | Pin Functions p.3; 7.1 p.4; 7.5 p.6 |
| 4 | GND | ground | - | 0 V | Ground | Pin Functions p.3 |
| 5 | Q | logic_out | out | Swings GND to VCC; abs max -0.5 V to VCC+0.5 V when driving, 6.5 V powered off | Output, push-pull; drive as Q# | Pin Functions p.3; 7.1 p.4; 7.5 p.6 |
| 6 | CLR# | logic_in | in | Abs max -0.5 V to 6.5 V; operating 0 V to 5.5 V | Clear, active low: pull low to set Q low. Low pulse 2.7 ns min at 3.3 V; 1.2 ns inactive before the clock edge | Pin Functions p.3; 7.1 p.4; 7.3 p.5; 7.6 p.6 |
| 7 | PRE# | logic_in | in | Abs max -0.5 V to 6.5 V; operating 0 V to 5.5 V | Preset, active low: pull low to set Q high | Pin Functions p.3; 7.1 p.4; 7.3 p.5 |
| 8 | VCC | power_in | in | Abs max -0.5 V to 6.5 V; operating 1.65 V to 5.5 V | 10 uA max quiescent. Cpd 37 pF at 3.3 V, 40 pF at 5 V | Pin Functions p.3; 7.1 p.4; 7.3 p.5; 7.5 p.6; 7.8 p.7 |

## Absolute maximum ratings (7.1 p.4)

- VCC — -0.5 to 6.5 V; VI — -0.5 to 6.5 V
- VO — -0.5 to 6.5 V in the power-off state; -0.5 V to VCC + 0.5 V in the high or low state
- Input and output clamp current — -50 mA; continuous output current +-50 mA; through VCC or GND +-100 mA
- Tstg -65 to 150 C. No junction temperature figure is given
- ESD — HBM 2000 V, CDM 1000 V (7.2 p.4)

## Switching (7.7 p.6; CL 50 pF, 500 ohm at 3.3 V and 5 V)

- VCC 3.3 V, -40 to 85 C: CLK to Q 2.2 to 5.9 ns; CLK to Q# 2.6 to 6.2 ns; PRE or CLR low to Q or Q# 1.7 to 5.9 ns
- VCC 3.3 V, -40 to 125 C: CLK to Q 2.2 to 7.9 ns; CLK to Q# 2.6 to 8.2 ns; PRE or CLR low to Q or Q# 1.7 to 7.9 ns
- VCC 5 V, -40 to 85 C: 1.4 to 4.1 ns, 1.6 to 4.4 ns, 1.6 to 4.1 ns; to 125 C: 6.1, 6.4, 6.1 ns max
- fmax 175 MHz min at 3.3 V, 200 MHz at 5 V
- No typical delay is tabulated
- Operating -40 to 125 C for DCU (7.3 p.5); RθJA 227 C/W (7.4 p.5)
