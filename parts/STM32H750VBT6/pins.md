# STM32H750VBT6 — 32-bit Arm Cortex-M7 480 MHz MCU, 128 Kbyte flash, 1 Mbyte RAM, LQFP100

- datasheet: datasheet.pdf — ST DS12556 Rev 7, revised March 2023 (covers STM32H750VB/ZB/IB/XB
  as one combined datasheet). ST's own site lists a newer DS12556 Rev 8 (January 2026), but
  st.com refused every scripted download attempt (TLS connects, then resets or times out —
  looks like bot protection); Rev 7 was pulled instead from a SparkFun-hosted mirror
  (cdn.sparkfun.com) and its PDF metadata/title page/revision-history table were read directly
  to confirm it is genuinely DS12556 Rev 7, dated 31-Mar-2023, for these four part numbers. Rev
  7's own change-log (Table 224) lists nothing touching Table 7 (pin/ball definition) or Table 19
  (voltage characteristics/abs max) since at least Rev 6, so the pinout and abs-max facts below
  should hold for Rev 8 too — but if a future review needs a fact this file doesn't have, get
  Rev 8 rather than assume.
- package: LQFP100, 100-pin, 14x14 mm. Pin numbering below is LQFP100 position, confirmed
  against the local CubeMX MCU database (source "CubeMX XML" in the table), which lists exactly
  100 `<Pin>` elements for this part — matching the package.
- supply pin: 11 (VDD), 6 (VBAT), 21 (VDDA)
- extracted: 2026-08-04

Sources cited below:
- "DS Table 19 p.94" = Table 19: Voltage characteristics, §6.2 Absolute maximum ratings, p.94 of
  datasheet.pdf (DS12556 Rev 7) — this is the datasheet abs-max table, not RM0433.
  Note 2/3/4 under that table: the FT extended range requires internal pull-up/pull-down
  disabled above 4 V, and applies only to the supply rail actually feeding that pin's I/O
  structure.
- "DS Table 7 pp.59-66" = Table 7: STM32H750xB pin/ball definition (the per-pin I/O structure /
  5 V-tolerance column), §Pin descriptions, pp.59-66 of datasheet.pdf.
- "DS §6.3.2 Table 23 p.96" = VCAP external capacitor, §6.3.2, p.96.
- "DS §6.3.16 Table 63 p.134" = NRST pin characteristics, §6.3.16, p.134.
- "DS Table 86 note4 p.160" = ADC accuracy table footnote giving VREF+ operating range.
- "CubeMX XML" = local file
  `.../com.st.stm32cube.common.mx_6.15.0.202507011659/db/mcu/STM32H750VBTx.xml`, `<Pin Name=...
  Position=... Type=...>` elements — used only for pin-name-to-LQFP100-number mapping, not for
  any electrical fact.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 11,27,50,75,100 | VDD | power_in | in | -0.3 to 4.0 V abs max | main digital supply, 5 pins on this package | DS Table 19 p.94 |
| 21 | VDDA | power_in | in | -0.3 to 4.0 V abs max | analog supply | DS Table 19 p.94 |
| 6 | VBAT | power_in | in | -0.3 to 4.0 V abs max | battery/backup domain supply, independent of VDD | DS Table 19 p.94 |
| 10,26,49,74,99 | VSS | ground | - | 0 V reference | digital ground, 5 pins; \|VSSx-VSS\| must stay within 50 mV of each other | DS Table 19 p.94 |
| 19 | VSSA | ground | - | 0 V reference | analog ground | DS Table 19 p.94 |
| 20 | VREF+ | analog_in | in | -0.3 to 4.0 V abs max; operating range VSSA to VDDA (≥1.6 V typ. when used with the ADC) | reference input for ADC/DAC; on some packages internally strapped to VDDA — verify on this board before assuming it's independently driven | DS Table 19 p.94 (abs max, falls under "any other pins"); DS Table 86 note4 p.160 (operating range) |
| 48,73 | VCAP | power_out | out | internal LDO core-regulator output — do not drive from outside the package | needs 2.2 µF ±20% external cap to VSS, ESR < 100 mΩ, one per VCAP pin (2 total); if the internal regulator is bypassed, replace with two 100 nF caps instead. A 5 V (or any external drive) here is a defect regardless of magnitude | DS §6.3.2 Table 23 p.96 |
| 14 | NRST | logic_od | io | -0.3 to 4.0 V abs max | bidirectional reset, CMOS input driver, embedded weak pull-up Rpu ≈ 30-50 kΩ; not an FT or TT pin, governed by the "any other pins" abs-max row | DS Table 19 p.94; DS §6.3.16 Table 63 p.134 (pull-up) |
| 94 | BOOT0 | logic_in | in | 0 to 9.0 V abs max | dedicated boot-strap pin, its own abs-max row — tolerates up to 9 V, unlike ordinary GPIO | DS Table 19 p.94 |
| 17,18 | PC2_C, PC3_C | analog_in | in | -0.3 to 4.0 V abs max (TT_a — 3.3 V tolerant only) | ADC3-only analog inputs, pin type "ANA" in the datasheet (no digital function); **NOT 5 V tolerant** | DS Table 7 p.61 (I/O structure column); DS Table 19 p.94 (TT_xx row) |
| 28,29,31,32,33,37,38,39 | PA4, PA5, PA7, PC4, PC5, PE7, PE8, PE9 | logic_io | io | -0.3 to 4.0 V abs max (TT_a/TT_ha — 3.3 V tolerant only) | 8 general-purpose I/O pins marked TT (not FT) in the pin/ball table — several are ADC/DAC-shared; **NOT 5 V tolerant**, a 5 V signal here is a defect | DS Table 7 pp.62-64 (I/O structure column); DS Table 19 p.94 (TT_xx row) |
| * | (all other pins) | logic_io | io | -0.3 to VDD+4.0 V abs max | every remaining pin (72 of the 82 GPIOs) is marked FT / FT_h / FT_f / FT_u / FT_a / FT_ha / FT_fh / FT_fha / FT_fa in the pin/ball table — 5 V tolerant. True abs-max upper bound is Min(VDD, VDDA, VDD33USB, VBAT) + 4.0 V (simplified to VDD here since those rails are normally tied together on a board); above 4 V the pin's internal pull-up/pull-down resistors must be disabled (DS Table 19 note 4). FT_u pins reference the internal 3.3 V USB regulator rail instead of VDD33USB pin (not broken out on LQFP100) | DS Table 19 p.94; DS Table 7 pp.59-66 (I/O structure column, FT designation) |
