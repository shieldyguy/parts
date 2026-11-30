# TPS7A4501KTTR — TI adjustable 1.5 A low-dropout linear regulator, 1.21 to 20 V out, TO-263-5

- datasheet: datasheet.pdf — TI TPS7A45xx, SLVS720F, June 2008, revised November 2015
- package: TO-263-5 (KTT), five leads and the tab (Pin Configuration p.3). The filed symbol and
  footprint number the tab as pin 6; the datasheet calls it the exposed thermal pad, connected to GND.
- supply pin: 2 (IN)
- extracted: 2026-11-30

Drafted by Claude from the datasheet, 2026-11-30; Chris to ratify.

The 4501 is the adjustable one: pin 5 is ADJ (Device Comparison Table p.3). The fixed versions
(4515, 4518, 4525, 4533) have SENSE there, with a 600 µA bias: never copy that row across.
Output: VOUT = 1.21 V x (1 + R2/R1) + IADJ x R2, R1 from ADJ to GND, R2 from OUT to ADJ, IADJ
3 µA typ into the pin; R1 under 4.17 kΩ keeps the bias error small (Equation 1 p.13-14, p.18).
Stable with ceramics: 10 µF minimum on OUT, ESR 3 Ω or less (p.3, p.17). The same die as the LT1963A.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | SHDN | logic_in | in | -20 to 20 V abs max; 0 to 20 V operating | active low: output on above 2 V (0.9 V typ rising), off below 0.25 V (0.75 V typ falling). Pin current 3 µA typ, 20 µA max at 20 V. Tie to IN when unused; open is shutdown | §6 p.3; §7.1, §7.3 p.4; §7.5 p.6 |
| 2 | IN | power_in | in | -20 to 20 V abs max; 2.5 to 20 V operating | minimum input 1.9 V typ at 0.5 A, 2.1 typ / 2.5 max at 1.5 A; otherwise VOUT plus dropout. Withstands a reversed input: 300 µA max at -20 V. A 1 to 10 µF ceramic at the pin when the source is far. IN to OUT differential ±20 V abs max | §6 p.3; §7.1, §7.3 p.4; §7.5 p.5-6 |
| 3 | GND | ground | - | 0 V | GND pin current rises with load: 1 mA typ at no load, 3.3 at 100 mA, 15 typ / 17 max at 500 mA, 80 typ / 90 max at 1.5 A (at VIN = VOUT + 1 V; less at higher VIN) | §6 p.3; §7.5 p.6 |
| 4 | OUT | power_out | out | -20 to 20 V abs max; 1.21 to 20 V set by the divider | 1.5 A; current limit 1.6 A min, 2 A typ into a short; short-circuit duration indefinite. Dropout 85 mV typ at 100 mA, 170 typ / 250 max at 500 mA, 300 typ / 450 max at 1.5 A. Noise 35 µVrms typ, 10 Hz to 100 kHz, at 1.5 A with 10 µF. Ripple rejection 68 dB typ at 120 Hz. Needs 10 µF or more, ESR 3 Ω or less | §6 p.3; §7.1 p.4; §7.5 p.6; p.17 |
| 5 | ADJ | analog_in | in | -7 to 7 V abs max; 1.21 V in regulation | the error amplifier's input, clamped inside to ±7 V. 1.197/1.21/1.222 V at 25 C, 1.174 to 1.246 V over line, load and temperature. Bias 3 µA typ, 7 µA max, into the pin | §6 p.3; §7.1 p.4; §7.5 p.5-6 |
| 6 | GND | ground | - | 0 V | the tab: connected to GND, soldered to the board for the rated thermal performance | §6 p.3 |

Junction 150 C abs max, -40 to 125 C recommended (§7.1, §7.3 p.4). KTT: RθJA 28.0 C/W, RθJC(bot)
0.3 C/W, RθJB 17.4 C/W (§7.4 p.5); the DCQ (SOT-223-6) is 50.5 C/W. Thermal limiting and reverse
protection on input, output and output-to-input (p.15). ESD 2 kV HBM, 1 kV CDM (§7.2 p.4).
