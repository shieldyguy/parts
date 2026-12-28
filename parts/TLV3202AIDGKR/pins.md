# TLV3202AIDGKR — dual 40 ns push-pull comparator, rail-to-rail input, 2.7 V to 5.5 V

- datasheet: datasheet.pdf — Texas Instruments SBOS561C, March 2012, revised May 2024
- package: VSSOP-8 (DGK), 3.00 mm x 3.00 mm body
- supply pin: 8 (VCC)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; pins checked against Figure 5-2 and the
TLV3202 pin table (p.3), limits against 6.1 and 6.3 (p.4). Texas Instruments' part, C478075.

The filed symbol writes TI's 1OUT, 1IN-, 1IN+ as OUT1, IN1-, IN1+; the numbers are TI's. Inputs
are clamped to both rails by diodes that conduct about 300 mV beyond a rail (7.3.2 p.11); an
input that can go further needs a series resistor that holds the current under 10 mA. Internal
hysteresis is 1.2 mV typical (6.5 p.5), no maximum given. No phase inversion with inputs beyond
the rails (8.1.1 p.12). "Large differential voltages greater than the supply voltage must be
avoided" (p.12).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT1 | logic_out | out | Swings GND to VCC | Push-pull. At VCC 5 V and 4 mA: 175 mV typ, 190 mV max above ground (225 mV over temperature); 120 mV typ, 140 mV max below VCC (170 mV over temperature). Short-circuit 40 mA min sinking, 52 mA min sourcing at 5 V; 13 and 15 mA min at 2.7 V. Abs max output short-circuit current 100 mA | Pin table p.3; 6.5 p.5; 6.7 p.6; 6.1 p.4 |
| 2 | IN1- | analog_in | in | Abs max -0.5 V to VCC+0.5 V; common mode -0.2 V to VCC+0.2 V | Negative input, comparator 1. 10 mA abs max input current. Bias 1 pA typ, 50 pA max at 25 C, 5 nA max over temperature | Pin table p.3; 6.1 p.4; 6.5 p.5 |
| 3 | IN1+ | analog_in | in | Abs max -0.5 V to VCC+0.5 V; common mode -0.2 V to VCC+0.2 V | Positive input, comparator 1 | Pin table p.3; 6.1 p.4; 6.5 p.5 |
| 4 | GND | ground | - | 0 V | Negative supply | Pin table p.3 |
| 5 | IN2+ | analog_in | in | Abs max -0.5 V to VCC+0.5 V; common mode -0.2 V to VCC+0.2 V | Positive input, comparator 2 | Pin table p.3; 6.1 p.4; 6.5 p.5 |
| 6 | IN2- | analog_in | in | Abs max -0.5 V to VCC+0.5 V; common mode -0.2 V to VCC+0.2 V | Negative input, comparator 2 | Pin table p.3; 6.1 p.4; 6.5 p.5 |
| 7 | OUT2 | logic_out | out | Swings GND to VCC | Push-pull, as OUT1 | Pin table p.3; 6.5 p.5 |
| 8 | VCC | power_in | in | Abs max 7 V; operating 2.7 V to 5.5 V | 40 uA typ, 50 uA max per comparator at 25 C and 5 V, 65 uA max over temperature | Pin table p.3; 6.1 p.4; 6.3 p.4; 6.5 p.5 |

## Absolute maximum ratings (6.1 p.4)

- Supply voltage — 7 V
- Signal input pins — -0.5 V to VCC + 0.5 V; -10 to 10 mA
- Output short-circuit current, to ground — 100 mA
- Operating -55 to 125 C; TJ 150 C; Tstg -65 to 150 C
- ESD — HBM +-2000 V, CDM +-1000 V for the TLV3202 (6.2 p.4)

## Characteristics

- Offset, TLV3202: 1 mV typ, 5 mV max at 25 C, 6 mV max -40 to 125 C; drift 1 typ, 10 uV/C max (6.5 p.5)
- Hysteresis 1.2 mV typ (6.5 p.5)
- Common-mode range 0.2 V beyond each rail, -40 to 125 C; CMRR 60 dB min, 70 dB typ at 5 V (6.5 p.5)
- Propagation delay, VCC 5 V, CL 15 pF: low to high 47 ns typ at 20 mV overdrive, 43 ns typ at 100 mV;
  high to low 45 and 42 ns typ; 50 ns max at 25 C, 55 ns max -40 to 125 C; skew 2 ns typ (6.6 p.5)
- At VCC 2.7 V: 47/42 ns low to high, 40/38 ns high to low, same maximums (6.8 p.6)
- Rise 2.9 ns, fall 3.7 ns typ at 5 V (6.6 p.5)
- Thermal, DGK: RθJA 201.9 C/W, RθJC(top) 92.5 C/W, RθJB 123.3 C/W (6.4 p.4)
