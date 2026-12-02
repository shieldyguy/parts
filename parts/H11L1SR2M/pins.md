# H11L1SR2M — Schmitt-trigger output optocoupler, SOP-6

- datasheet: NOT ON FILE. onsemi's H11L1M/H11L2M/H11L3M sheet is behind a
  download page and LCSC's copy behind a referer check; three fetches on
  2026-09-14 returned HTML. Numbers below come from the JLC/LCSC listing for
  C20082 (its attribute table mirrors the datasheet) except where marked
  "unverified", which are from memory of the onsemi sheet and need the PDF.
- package: SOP-6, 2.54 mm pitch (footprint SMD-6_L8.7-W6.5-P2.54-LS10.6-BL),
  pinout per part.json: 1 AN, 2 CAT, 3 NC, 4 VO, 5 GND, 6 VCC — the H11L1
  family's standard 6-pin order.
- supply pin: 6 (VCC)
- extracted: 2026-09-14

Drafted by Claude from the LCSC listing, 2026-09-14; not yet checked against the
datasheet, which is not on file.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | AN | led_anode | in | 30 mA continuous forward current abs max; VF 1.2 V typ | Input threshold current 1.6 mA max to switch on (H11L1 grade). A MIDI loop at 3.3 V through 10 R + 33 R + 220 R gives about 5 mA, three times the threshold. Turn-off threshold 0.3 mA min (unverified). | listing attributes |
| 2 | CAT | led_cathode | - | 6 V reverse abs max | Reverse voltage rating of the LED; the 1N4148 across it in midi-in-trs holds a reversed lead to one diode drop. | listing attributes |
| 3 | NC | nc | - | - | Not connected internally. | part.json |
| 4 | VO | logic_out | out | open collector, 50 mA sink abs max; VOL 0.4 V max | Schmitt trigger output. Needs a pull-up: 470 R to 3.3 V in midi-in-trs. Propagation delay 4 µs high and low, so 1 Mbit/s rated; MIDI's 32 µs bit is thirty times that. Output voltage abs max 16 V (unverified). | listing attributes |
| 5 | GND | ground | - | 0 V | | part.json |
| 6 | VCC | power_in | in | 3 to 15 V operating; 16 V abs max (unverified) | Runs from the S3's 3.3 V directly, which is why it was chosen over the 6N137 (4.5 to 5.5 V). Total dissipation 250 mW. Isolation 4.17 kVrms. | listing attributes |
