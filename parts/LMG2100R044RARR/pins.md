# LMG2100R044RARR — 100 V, 35 A GaN half-bridge power stage with integrated driver, 4.4 mohm

- datasheet: datasheet.pdf — Texas Instruments SNOSDF9B, July 2023, revised March 2024
- package: QFN-17_L5.5-W4.5-P0.50-TL_LMG2100R044, the filed name; TI's RAR, a 17-pin VQFN, 5.5 x 4.5 x 0.89 mm, exposed top (p.1, p.3)
- supply pin: 14 (VCC)
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21; pin table checked against Figure 4-1 and the
pin table on p.3, limits against 5.1 and 5.2 on p.4.

Two enhancement-mode GaN FETs and their driver. HI and LI are independent: there is no overlap
protection, and both high turns both FETs on (shoot-through, "can permanently damage the
device", 7.4 p.14). Dead time is the controller's job. The low-side gate is not clamped inside,
so VCC above 5.25 V goes straight onto the low-side gate (8.3 p.18); the high-side supply is
clamped at 5 V typical (7.3.3 p.13). AGND must not be joined directly to PGND on the board
(8.4.1 p.19); they are joined inside at the low-side source.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1-4,8,9,16 | NC | nc | - | - | Not connected internally; leave floating | Pin table p.3 |
| 5 | SW | power_out | out | Swings 0 V to the pin 7 rail; abs max -5 V to 93 V to PGND; recommended -5 V to 90 V | Switch node, joined inside to HS. 35 A continuous and 125 A for 300 us at TJ 25 C are absolute maximums. Slew rate 50 V/ns recommended maximum. Third-quadrant drop 1.5 V typ at 0.5 A when both FETs are off | Pin table p.3; 5.1 p.4; 5.2 p.4; 5.5 p.5 |
| 6,17 | PGND | ground | - | 0 V | Power ground, low-side FET source; 17 is the large bottom pad | Pin table p.3 |
| 7 | VIN | power_in | in | Abs max 0 V to 93 V; 100 V pulsed; recommended 0 V to 90 V | High-side FET drain. The 100 V figure is for 100 ms at most, 1000 pulses in the part's life, under 1 % duty. Input capacitors beside the pin, return on the layer below | Pin table p.3; 5.1 p.4 (note 2); 5.2 p.4; 8.4.1 p.19 |
| 10 | HB | power_in | in | Abs max -0.3 V to 100 V to AGND; 6 V max above pin 11; recommended 4 V to 5.25 V above pin 11 | Bootstrap rail. Capacitor to HS, 0.1 uF 16 V 0402 suggested; diode is inside (0.9 V typ at 100 mA, 1.85 ohm). Clamped to 4.65/5/5.2 V above HS. UVLO rising 2.5/3.2/3.9 V | Pin table p.3; 5.1 p.4; 5.2 p.4; 5.5 p.5; 8.2.2.2 p.15 |
| 11 | HS | power_out | out | Swings 0 V to the pin 7 rail; abs max -5 V to 93 V to AGND; 100 V pulsed | High-side source, the bootstrap capacitor's return; same node as SW | Pin table p.3; 5.1 p.4 |
| 12 | HI | logic_in | in | Abs max -0.3 V to 6 V; recommended 0 V to 6 V | High-side control. Rising threshold 1.87/2.06/2.22 V, falling 1.48/1.66/1.76 V, 400 mV hysteresis typ; 100/200/300 kohm pull-down. Takes 3.3 V and 5 V logic whatever VCC is. Minimum pulse that changes the output 10 ns typ | Pin table p.3; 5.1 p.4; 5.2 p.4; 5.5 p.5-6; 7.3.1 p.12 |
| 13 | LI | logic_in | in | Abs max -0.3 V to 6 V; recommended 0 V to 6 V | Low-side control; thresholds and pull-down as HI | Pin table p.3; 5.1 p.4; 5.2 p.4; 5.5 p.5 |
| 14 | VCC | power_in | in | Abs max -0.3 V to 6 V; recommended 4.75 V to 5.25 V | 5 V bias. UVLO rising 3.2/3.8/4.5 V, falling 3.0/3.6/4.3 V. 0.09 mA quiescent typ; 7.5 mA typ, 15 mA max at 500 kHz, 50 % duty, VIN 48 V. 100 nF at the pin plus 220 nF to 10 uF | Pin table p.3; 5.1 p.4; 5.2 p.4; 5.5 p.5; 8.3 p.18 |
| 15 | AGND | ground | - | 0 V | Analog ground; reference for HI, LI and VCC. Not joined directly to PGND on the board | Pin table p.3; 8.4.1 p.19 |

## Absolute maximum ratings (5.1 p.4)

- VIN to PGND — 0 to 93 V; 100 V pulsed, 100 ms maximum, 1000 pulses in a lifetime, under 1 % duty
- HB to AGND — -0.3 to 100 V; HB to HS — -0.3 to 6 V; HB to VCC — 0 to 93 V
- HS to AGND — -5 to 93 V; 100 V pulsed. SW to PGND — -5 to 93 V
- HI, LI, VCC to AGND — -0.3 to 6 V
- IOUT from SW — 35 A continuous, 125 A pulsed for 300 us, both at TJ 25 C
- TJ — -40 to 150 C; Tstg — -40 to 150 C
- ESD — HBM +-500 V, CDM +-500 V (5.3 p.4)

## Characteristics

- RDS(on) high side 4.4 mohm typ, 6.0 mohm max; low side 4.3 mohm typ, 5.7 mohm max; 16 A, TJ 25 C (5.5 p.5)
- RDS(on) against temperature: about 1.56 times the 25 C value at 125 C, 1.4 times at 100 C, read off
  Figure 5-6 (p.7, ID 16 A, VGS 5 V). No 125 C figure is tabulated
- COSS 364 pF typ, 478 pF max at 50 V; COSS(ER) 441 pF, COSS(TR) 548 pF, 0 to 50 V; CWELL 30 pF, SW to PGND (5.5 p.6)
- QOSS 55 nC typ, 80 nC max at 50 V: the sum of both FETs and the driver's well (5.5 p.6). Per FET,
  Figure 5-4 p.7 reads about 22 nC at 36 V and 27 nC at 50 V, EOSS about 0.45 uJ at 36 V
- QG 7.3 nC typ, 9.3 nC max per FET at 50 V, 16 A; QRR of the FETs 0 nC (5.5 p.6)
- Propagation delay 35 ns typ rising, 33 ns typ falling, 50 ns max each, HI and LI alike, at VIN 48 V;
  matching tMON and tMOFF 2 ns typ, 8 ns max (5.5 p.6)
- Thermal: RθJA 29 C/W, RθJC(top) 0.7 C/W, RθJB 6.2 C/W, ψJT 2.8 C/W, ψJB 5.5 C/W (5.4 p.5)
- Operating temperature -40 to 125 C (package addendum p.23)
- VCC current against frequency: no graph. The one switching point is ICCO at 500 kHz above; the gate
  drive part of it follows 2 x QG x VCC x fSW (Equation 3, 8.2.2.4 p.17)
