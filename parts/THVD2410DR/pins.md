# THVD2410DR — TI half-duplex RS-485 transceiver, +/-70 V bus fault, 3.3-5 V, 500 kbps, SOIC-8

- datasheet: datasheet.pdf — TI SLLSF20B (Rev B), July 2019, revised October 2021
- package: SOIC-8 (D). Pin functions Table 5-1 p.3: 1 R, 2 /RE, 3 DE, 4 D, 5 GND, 6 A,
  7 B, 8 VCC. The filed symbol names pin 2 "RE#".
- supply pin: 8 (VCC)
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

One supply, 3 to 5.5 V, which sets the logic side: on 3.3 V the logic pins are 3.3 V pins.
A and B survive +/-70 V DC in every mode, driver on or off (p.1 Description), and work
across +/-25 V of common mode. The receiver fails safe high on an open, shorted or idle
bus by itself (§8.3.5 p.13).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | R | logic_out | out | 0 to VCC | VOH VCC-0.4 V at -8 mA, VOL 0.4 V at 8 mA; high-impedance while /RE is high; IOR +/-8 mA working, +/-24 mA abs max | §6.1 p.4; §6.4 p.5; §6.7 p.6 |
| 2 | /RE | logic_in | in | -0.3 to 5.7 V abs max; VIH 2 V, VIL 0.8 V | active low; 2 Mohm internal pull-up, so open = receiver off | §6.1 p.4; §6.4 p.5; Table 5-1 p.3 |
| 3 | DE | logic_in | in | -0.3 to 5.7 V abs max; VIH 2 V, VIL 0.8 V | active high; 2 Mohm internal pull-down, so open = driver off | §6.1 p.4; §6.4 p.5; Table 5-1 p.3 |
| 4 | D | logic_in | in | -0.3 to 5.7 V abs max; VIH 2 V, VIL 0.8 V | internal pull-up to VCC: open with DE high drives A high | §6.1 p.4; §8.4 p.13 |
| 5 | GND | ground | - | 0 V | | Table 5-1 p.3 |
| 6 | A | logic_io | io | -70 to 70 V abs max; -25 to 25 V working | IOS +/-250 mA max with A or B anywhere in -70 to 70 V; VOD 1.5 V min into 54 ohm; bus input current 250 uA max at 25 V; VTH+ 40-200 mV, VTH- -200 to -40 mV, fail-safe threshold +/-40 mV; IEC 61000-4-2 12 kV contact and air, IEC 61000-4-4 4 kV; 50 pF A to B | §6.1 p.4; §6.3 p.4; §6.4 p.5; §6.7 p.6 |
| 7 | B | logic_io | io | -70 to 70 V abs max; -25 to 25 V working | as A, the inverting line | §6.1 p.4; §6.3 p.4; §6.7 p.6 |
| 8 | VCC | power_in | in | 3 to 5.5 V; -0.5 to 7 V abs max | 100 nF at the pin (Figure 9-6 p.19) | §6.1 p.4; §6.4 p.5 |

Thermal shutdown 150 C min (§6.7 p.6). For 1 kV IEC 61000-4-5 surge TI puts an SMAJ30CA
on each bus line, chosen so the diodes do not conduct when the bus is shorted to a 24 V
rail (§9.2.2 p.19).
