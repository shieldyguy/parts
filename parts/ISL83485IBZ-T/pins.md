# ISL83485IBZ-T — 3.3V, low power, high speed RS-485/RS-422 transceiver (half duplex)

- datasheet: datasheet.pdf — Renesas/Intersil FN6052 Rev.5.00, Nov 21, 2018
- package: 8 Ld SOIC (JEDEC M8.15) — ISL83483/ISL83485 pinout
- supply pin: 8 (VCC)
- extracted: 2026-08-04

Logic-side pins (RO, RE, DE, DI) survive -0.5V to +7V and switch at CMOS/TTL levels (VIH ≥2V, VIL ≤0.8V),
so the 3.3V STM32 driving them is well inside limits. Bus-side pins (A/Y, B/Z) are rated far wider,
-8V to +12.5V, to survive fault/ground-offset conditions on a multi-drop RS-485 bus — that asymmetry
is the reason this part exists on the board.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | RO | logic_out | out | Push-pull 0–VCC (VOH=VCC-0.4V min, VOL=0.4V max @ IO=4mA); abs max -0.5V to VCC+0.5V | Receiver output to MCU; high-Z when RE is high | §Pin Descriptions p.3; §Absolute Maximum Ratings p.5; §Electrical Specifications p.5 |
| 2 | RE̅ | logic_in | in | Abs max -0.5V to +7V; VIH ≥2V, VIL ≤0.8V | Receiver output enable, active low | §Pin Descriptions p.3; §Absolute Maximum Ratings p.5; §Electrical Specifications p.5 |
| 3 | DE | logic_in | in | Abs max -0.5V to +7V; VIH ≥2V, VIL ≤0.8V | Driver output enable, active high | §Pin Descriptions p.3; §Absolute Maximum Ratings p.5; §Electrical Specifications p.5 |
| 4 | DI | logic_in | in | Abs max -0.5V to +7V; VIH ≥2V, VIL ≤0.8V | Driver input | §Pin Descriptions p.3; §Absolute Maximum Ratings p.5; §Electrical Specifications p.5 |
| 5 | GND | ground | - | 0V | Ground | §Pin Descriptions p.3 |
| 6 | A/Y | logic_io | io | Abs max -8V to +12.5V; -7V to +12V common-mode operating range | Half-duplex bus pin: noninverting receiver input when DE=0, noninverting driver output when DE=1; short-circuit protected | §Pin Descriptions p.3; §Absolute Maximum Ratings p.5; §Features p.1 |
| 7 | B/Z | logic_io | io | Abs max -8V to +12.5V; -7V to +12V common-mode operating range | Half-duplex bus pin: inverting receiver input when DE=0, inverting driver output when DE=1; short-circuit protected | §Pin Descriptions p.3; §Absolute Maximum Ratings p.5; §Features p.1 |
| 8 | VCC | power_in | in | Operating 3V–3.6V; abs max 7V to ground | System power supply | §Pin Descriptions p.3; §Absolute Maximum Ratings p.5 |
