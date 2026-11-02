# HT16K33A-28SSOP — RAM-mapped 16×8 LED controller driver with 13×3 key scan, I2C

- datasheet: datasheet.pdf — Holtek HT16K33A, Rev. 1.00, May 11, 2022 (English; LCSC's
  copy for C5444738 is the Chinese Rev. 1.10, 2025-09-04, same pinout)
- package: 28-pin SSOP-A (JLC footprint SSOP-28_L9.9-W3.9-P0.64-LS6.0-BL), pinout p.2
- supply pin: 28 (VDD), 1 (VSS)
- extracted: 2026-11-02

Drafted by Claude from the datasheet, 2026-11-02; Chris to ratify.

Pin numbering agrees between symbol and datasheet: part.json's symbol gives
1 VSS, 2 COM0/AD, 3-5 COM1/KS0..COM3/KS2, 6-9 COM4..COM7, 10 ROW15/K13/INT,
11-22 ROW14/K12..ROW3/K1, 23 ROW2/A0, 24 ROW1/A1, 25 ROW0/A2, 26 SCL, 27 SDA,
28 VDD, matching the 28 SOP-A/SSOP-A drawing on p.2. Note the 20- and 24-pin
packages renumber the ROW/K/A functions (p.2); these rows are the 28-pin only.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 28 | VDD | power_in | in | 6.5 V abs max (VSS-0.3 to VSS+6.5); operate 4.5-5.5 V | IDD 1 mA typ, 2 mA max no load; ISTB 1 µA typ, 10 µA max. POR needs VDD slew ≥ 0.05 V/ms and, after a drop below 4.5 V, 20 ms at 0 V (tOFF); no I2C for 1 ms after power-on. App circuit: 0.1 µF at VDD | Abs Max p.4; DC p.4; AC p.5; POR p.6; app circuit p.25 |
| 1 | VSS | ground | - | - | ground; COM sink current returns here (up to 8 × 200 mA during a COM slot if every ROW is lit, see COM rows) | p.3 |
| 27 | SDA | logic_od | inout | VSS-0.3 to VDD+0.3 | VIH 0.7 VDD, VIL 0.3 VDD (Schmitt); IOL 6 mA min at 0.4 V; 400 kHz max; needs a pull-up (app circuit 4.7 kΩ to VDD) | Abs Max p.4; DC p.4; I2C p.5; p.25 |
| 26 | SCL | logic_in | in | VSS-0.3 to VDD+0.3 | VIH 0.7 VDD, VIL 0.3 VDD (Schmitt); input only; pull-up 4.7 kΩ in app circuit. A 3.3 V master fails VIH (3.15 V at 4.5 V) | Abs Max p.4; DC p.4; p.25 |
| 2 | COM0/AD | logic_out | out | 0 to VDD | LED common (cathode side), active low in its display slot, Hi-Z otherwise; drives HIGH for 256 µs at the start of each key-scan period: the source for address straps (diode + 39 kΩ to ROW0-2). IOL3 (COM sink) 160 min/200 typ mA at VOL 0.3 V; IOH2 (COM0-3 source) 20 min/25 typ/40 max mA at VDD-2 V | p.3; DC p.4-5; waveform p.10; addressing p.20 |
| 3 | COM1/KS0 | logic_out | out | 0 to VDD | LED common (active low in display) and key-scan source KS0 (HIGH 256 µs in key scan); sink 200 mA typ, source 20-40 mA | p.3; DC p.5; waveform p.10; keyscan p.12 |
| 4 | COM2/KS1 | logic_out | out | 0 to VDD | as COM1, key-scan source KS1 | p.3; p.5; p.10; p.12 |
| 5 | COM3/KS2 | logic_out | out | 0 to VDD | as COM1, key-scan source KS2 | p.3; p.5; p.10; p.12 |
| 6 | COM4 | logic_out | out | 0 to VDD | LED commons only: active low in their slot, Hi-Z otherwise (Hi-Z through key scan); sink 160 min/200 typ mA at 0.3 V | p.3; p.5; p.10 |
| 7 | COM5 | logic_out | out | 0 to VDD | LED commons only: active low in their slot, Hi-Z otherwise (Hi-Z through key scan); sink 160 min/200 typ mA at 0.3 V | p.3; p.5; p.10 |
| 8 | COM6 | logic_out | out | 0 to VDD | LED commons only: active low in their slot, Hi-Z otherwise (Hi-Z through key scan); sink 160 min/200 typ mA at 0.3 V | p.3; p.5; p.10 |
| 9 | COM7 | logic_out | out | 0 to VDD | LED commons only: active low in their slot, Hi-Z otherwise (Hi-Z through key scan); sink 160 min/200 typ mA at 0.3 V | p.3; p.5; p.10 |
| 25 | ROW0/A2 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode side), active high in display. Address bit A2 read during key scan: open = 0 (internal pull-low, RPL ≥ 250 kΩ), 39 kΩ + diode from COM0/AD = 1. Row source as ROW3 | p.3; DC p.4; addressing p.20; app note p.25 |
| 24 | ROW1/A1 | logic_io | inout | VSS-0.3 to VDD+0.3 | as ROW0, address bit A1 | p.3; p.20; p.25 |
| 23 | ROW2/A0 | logic_io | inout | VSS-0.3 to VDD+0.3 | as ROW0, address bit A0 | p.3; p.20; p.25 |
| 22 | ROW3/K1 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K1 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 21 | ROW4/K2 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K2 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 20 | ROW5/K3 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K3 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 19 | ROW6/K4 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K4 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 18 | ROW7/K5 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K5 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 17 | ROW8/K6 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K6 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 16 | ROW9/K7 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K7 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 15 | ROW10/K8 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K8 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 14 | ROW11/K9 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K9 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 13 | ROW12/K10 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K10 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 12 | ROW13/K11 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K11 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 11 | ROW14/K12 | logic_io | inout | VSS-0.3 to VDD+0.3 | LED row (anode), active high in display; key input K12 in key scan (pull-low ≥ 250 kΩ). IOH1 ROW source 20 min/25 typ/40 max mA at VDD-2 V, 25/30/50 mA at VDD-3 V, matched within 5 %: a current-limited source, ROWs go "directly to the LED panel"; unused ROWs left open | p.3; DC p.4-5; row driver p.9; keyscan p.12 |
| 10 | ROW15/K13/INT | logic_io | inout | VSS-0.3 to VDD+0.3 | ROW15/K13 by default (ROW/INT register A0h, row/int = 0 at power-on); INT output (IOL2 6 mA at 0.4 V) only if that bit is set. Polling the INT flag (60h) or key RAM (40h-45h) needs no pin | p.3; p.4; POR p.6; ROW/INT reg p.7-8; key read p.15 |

Key matrix: 13 × 3 = 39 keys, KS0-KS2 (COM1-3) × K1-K13 (ROW3-15), p.12. One
small-signal diode per key when more than one key shares a KS line (p.12);
without diodes two keys short KS lines together and may damage the device
(p.16); one diode per KS line instead allows at most two keys down (p.16).
Debounce: a key must read pressed in two scans, over 20 ms (p.12). Display
frame 9.5 ms typ at 1/9 duty: each COM slot 1024 µs of 9504 µs (p.5, p.10).
Dimming 1/16 to 16/16 PWM (p.11). Key RAM is read from 40h, all six bytes in
one transaction (p.15). 7-bit address 1110 A2 A1 A0: 0x70 with A2-A0 open (p.21).
