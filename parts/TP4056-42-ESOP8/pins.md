# TP4056-42-ESOP8 — TOPPOWER 1 A standalone linear Li-ion charger, 4.2 V float, ESOP-8

- datasheet: datasheet.pdf — NanJing Top Power TP4056, REV_2.4
- package: ESOP-8 (SOP-8 with exposed pad); the filed symbol numbers the pad 9
- supply pin: 4 (VCC)
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03; checked against pp.2, 5, 7, 10-13.

Sources: "p.2" = features and Absolute Maximum Ratings; "p.5" = Electrical Characteristics
(VCC = 5 V, 25 C; dot rows over -40 to 85 C); "p.7" = Pin Functions; "p.10-13" = applications
(10 uF on BAT, CE, thermal, VCC bypass).

Charge current I = 1100 x VPROG / RPROG with VPROG = 1.0 V in CC mode: 1.1k gives 1000 mA
(850-1150), 2.2k gives 500 mA (425-575). Trickle below 2.9 V (2.8-3.0) at about 1/10; C/10
termination; recharge 150 mV below float. Thermal foldback near 145 C junction: RON 650 mOhm
and a linear pass, so from 5 V into a 3.7 V cell at 1 A the chip burns about 1.3 W and will
fold back on a small board (p.12). Capacitors: 10 uF on BAT (p.10); a ceramic bypass on VCC,
with 1.5 ohm in series if the input is hot-plugged, against the ringing transient (p.13). The
library's 10 uF 50 V 1206 (CL31A106KBHNNNE) covers both.

Odd in the sheet: the absolute-maximum list prints "BAT: -0.3V~0.7V", plainly a typo for 7 V
(the float is 4.2 V, and the operating table puts VBAT at 4.2 V); the CHRG/STDBY line reads
"EMBED PBrush" in the PDF text, -0.3 to 10 V. Nothing in the sheet says what the exposed pad
joins; it is the die paddle, tied to GND by convention and for heat (p.12 asks for wide copper).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | TEMP | analog_in | in | -0.3 to 10 V abs max | NTC sense; charging pauses outside 45% to 80% of VCC; ground it to disable | p.2; p.5; p.7 |
| 2 | PROG | analog_in | in | -0.3 to VCC+0.3 | RPROG to GND sets the current (1.1k = 1 A); reads 1.0 V in CC, 0.1 V when recharge pending; float = shutdown; 1200 uA abs max | p.2; p.5; p.7 |
| 3 | GND | ground | - | 0 V | | p.7 |
| 4 | VCC | power_in | in | -0.3 to 8 V abs max | operating 4.0 to 8.0 V (5 typ); UVLO 3.5-3.9 V rising, 200 mV hysteresis; must sit 60-140 mV above BAT to start; ceramic bypass, 1.5 ohm in series for hot-plug | p.2; p.5; p.7; p.13 |
| 5 | BAT | power_out | out | -0.3 to 7 V abs max | to the cell +; float 4.158-4.242 V (0-85 C); 1200 mA abs max; under 2 uA drawn from the cell when VCC is gone; 10 uF to GND. The sheet prints 0.7 V (typo) | p.2; p.5; p.7; p.10 |
| 6 | STDBY# | logic_od | out | -0.3 to 10 V abs max | open drain, low when charge completes; 0.6 V max at 5 mA (LED sink) | p.2; p.5; p.7 |
| 7 | CHRG# | logic_od | out | -0.3 to 10 V abs max | open drain, low while charging; 0.6 V max at 5 mA | p.2; p.5; p.7 |
| 8 | CE | logic_in | in | -0.3 to 10 V abs max | chip enable, high = charge, low = shutdown; TTL/CMOS levels (no threshold given) | p.2; p.7; p.11 |
| 9 | EP | ground | - | 0 V | exposed pad; tie to GND copper for heat | p.12 |
