# H11L1SR2M — Schmitt-trigger output optocoupler, 6-pin DIP gull-wing (SMD)

- datasheet: datasheet.pdf — Fairchild H11L1M, H11L2M, H11L3M Rev. 1.0.7
- package: SMD-6_L8.7-W6.5-P2.54-LS10.6-BL (6-pin DIP body, surface-mount leads, 2.54 mm pitch);
  1 AN, 2 CAT, 3 NC, 4 VO, 5 GND, 6 VCC
- supply pin: 6 (VCC)
- extracted: 2026-12-03

First drafted by Claude from the LCSC listing, 2026-09-14, when the datasheet was not on file;
re-read against the filed datasheet by Claude, 2026-12-03, every row checked against p.3
(Absolute Maximum Ratings) and p.4 (Electrical Characteristics, 25 C). Nothing the listing gave
was wrong; the figures then marked "unverified" (VO 16 V, VCC 16 V, IF(off) 0.3 mA) are on the page.

The H11L1 grade switches on at 1.6 mA LED current max (H11L2 10 mA, H11L3 5 mA). A MIDI loop at
3.3 V through 10 R + 33 R + 220 R gives about 5 mA, three times the threshold; it switches off
below 0.3 mA min. Hysteresis IF(off)/IF(on) 0.5 to 0.9. Output open collector, needs a pull-up
(470 R to 3.3 V in midi-in-trs); 1 Mbit/s, ton and toff 4 us max, so MIDI's 32 us bit is easy.
Runs from 3.3 V directly (3 V min), which is why it was chosen over the 6N137. Total dissipation
250 mW at 25 C.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | AN | passive | in | - | LED anode: 30 mA continuous, 100 mA peak (1 us, 300 pps); VF 1.2 V typ, 1.5 max at 10 mA; IF(on) 1.6 mA max, IF(off) 0.3 mA min | p.3; p.4 |
| 2 | CAT | passive | - | 6 V | LED cathode; 6 V reverse abs max; the 1N4148 across the LED in midi-in-trs holds a reversed lead to one diode drop | p.3 |
| 3 | NC | nc | - | - | not connected internally | p.2 |
| 4 | VO | logic_od | out | 0 to 16 V | open-collector Schmitt output; 50 mA abs max; VOL 0.4 V max at 270 R / 5 V; leakage 100 uA max at 15 V | p.3; p.4 |
| 5 | GND | ground | - | 0 V | detector ground | p.2 |
| 6 | VCC | power_in | in | 0 to 16 V | detector supply, 3 to 15 V operating, 16 V abs max; 1.6 mA typ, 5 mA max | p.3; p.4 |
