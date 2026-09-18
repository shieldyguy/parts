# TCAN1044AVDRQ1 — TI automotive CAN FD transceiver, +/-58 V bus fault, VIO pin, SOIC-8

- datasheet: datasheet.pdf — TI SLLSFJ3D (Rev D), August 2023, revised October 2024 (English;
  LCSC links the Chinese ZHCSO44C)
- package: SOIC-8 (D). Pin functions Table 5-1 p.3: 1 TXD, 2 GND, 3 VCC, 4 RXD, 5 VIO (the
  V suffix; NC on parts without it), 6 CANL, 7 CANH, 8 STB. The filed symbol names pin 5
  "NC/VIO".
- supply pin: 3 (VCC, 5 V); 5 (VIO, the logic side)
- extracted: 2026-09-18

Drafted by Claude from the datasheet, 2026-09-18; Chris to ratify.

Two supplies. VCC runs the bus side and must be 4.5 to 5.5 V; VIO sets the logic levels and
takes 1.7 to 5.5 V, so on a 3.3 V MCU the logic pins are 3.3 V pins. TXD and STB carry
internal pull-ups (to VIO); a floating STB puts the part in standby, off the bus.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | TXD | logic_in | in | -0.3 to 6 V abs max; VIH 0.7 VIO, VIL 0.3 VIO | internal pull-up, IIL -20 to -200 uA at 0 V; held low past tTXD_DTO 1.2-4.0 ms the driver turns off | §6.1 p.4; §6.8 p.7; §6.9 p.8; §8.3.3 p.17 |
| 2 | GND | ground | - | 0 V | | Table 5-1 p.3 |
| 3 | VCC | power_in | in | 4.5 to 5.5 V; -0.3 to 6 V abs max | ICC 70 mA max dominant into 60 ohm, 130 mA max dominant with the bus at +/-25 V; UVCC 4.2-4.4 V rising | §6.1 p.4; §6.4 p.4; §6.6 p.5 |
| 4 | RXD | logic_out | out | 0 to VIO; -0.3 to 6 V abs max | VOH 0.8 VIO at -1.5 mA, VOL 0.2 VIO at 1.5 mA; tri-stated unpowered; driven only once VIO is up | §6.1 p.4; §6.8 p.8; §8.3.1.4 p.16 |
| 5 | VIO | power_in | in | 1.7 to 5.5 V; -0.3 to 6 V abs max | IIO 300 uA max dominant; UVVIO 1.56-1.65 V rising | §6.1 p.4; §6.4 p.5; §6.6 p.5 |
| 6 | CANL | logic_io | io | -58 to 58 V abs max; -12 to 12 V common mode working | VO(DOM) 0.5-2.25 V; IOS(SS_DOM) 115 mA max for CANL at -15 to 40 V; VDIFF CANH-CANL +/-45 V abs max; CI 20 pF max to GND; ISO 10605 8 kV contact unpowered and powered, 15 kV air powered | §6.1 p.4; §6.3 p.4; §6.8 pp.6-7 |
| 7 | CANH | logic_io | io | -58 to 58 V abs max; -12 to 12 V common mode working | VO(DOM) 2.75-4.5 V; IOS(SS_DOM) -115 mA max for CANH at -15 to 40 V; IOS(SS_REC) +/-5 mA with -27 to 32 V on both lines; ISO 7637-2 pulses 1 -100 V, 2a +75 V, 3a -150 V, 3b +100 V and ISO 7637-3 DCC slow +/-30 V (IEC 62228-3 / SAE J2962-2) | §6.1 p.4; §6.3 p.4; §6.8 pp.6-7 |
| 8 | STB | logic_in | in | -0.3 to 6 V abs max; VIH 0.7 VIO, VIL 0.3 VIO | internal pull-up, IIL -2 to -20 uA; high = standby (1.5 uA from VCC), low = normal; tie to GND for normal only | §6.8 p.8; §8.3.1.7 p.16 |

Thermal shutdown 175 C min (§6.7 p.6) turns the driver off and leaves the receiver running
(§8.3.5 p.18). Unpowered, the bus pins leak 5 uA max at 5 V (§6.8 p.7).
