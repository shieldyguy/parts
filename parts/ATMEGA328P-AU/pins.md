# ATMEGA328P-AU — Microchip 8-bit AVR MCU, 32 KB flash, TQFP-32

- datasheet: datasheet.pdf — Microchip DS40002061B, ATmega48A/PA/88A/PA/168A/PA/328/P complete data sheet, 2020
- package: TQFP-32 (7 x 7 mm, 0.8 mm pitch)
- supply pin: 4 (VCC), 6 (VCC), 18 (AVCC)
- extracted: 2026-11-04

Drafted by Claude from the datasheet, 2026-11-04; Chris to ratify. 32 TQFP pinout (Figure 1-1) matches the filed symbol pin for pin. Read from the full data sheet, not datasheet-summary.pdf. Abs max (§29.1): any pin except RESET -0.5 V to VCC+0.5 V w.r.t. GND; RESET -0.5 V to 13.0 V; 40 mA DC per I/O pin; 200 mA through the VCC and GND pins. DC levels quoted from Table 30-1 (the -40 to 105 C common DC table; the 85 C chapter prints no common table in this file).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| * | general I/O | logic_io | io | -0.5 to VCC+0.5 | ports PB0-PB5, PC4-PC5, PD0-PD7; output swings 0 to VCC push-pull; VOL 0.9 V max at 20 mA / VOH 4.2 V min at -20 mA (VCC 5 V, 85 C); VOL 0.6 V / VOH 2.3 V at 10 mA (VCC 3 V); 40 mA per pin abs max; pull-up 20-50 kOhm; VIL 0.3 VCC, VIH 0.6 VCC (VCC 2.4-5.5 V); leakage 1 uA | §29.1 p.308; Table 30-1 p.322-323; §1.1 p.13 |
| 4,6 | VCC | power_in | in | 6.0 V abs max | digital supply; 1.8 to 5.5 V operating (speed grade sets the floor for a given clock); 200 mA max through VCC pins | §29.1 p.308; §1.1.1 p.13 |
| 3,5,21 | GND | ground | - | 0 V (reference) | ground; 200 mA max through GND pins | §1.1.2 p.13; §29.1 p.308 |
| 18 | AVCC | power_in | in | -0.5 to VCC+0.5 | ADC and PC0-PC3 / ADC6-ADC7 supply; connect to VCC even with the ADC unused, through a low-pass filter if used; must sit within VCC-0.3 to VCC+0.3 | §1.1.7 p.14; Table 29-15 p.319; §29.1 p.308 |
| 20 | AREF | analog_in | in | -0.5 to VCC+0.5 | ADC reference; external VREF 1.0 V to AVCC; when AVCC or the internal 1.1 V is selected the pin is driven from inside, so an external source here forbids those selections; capacitor to GND only otherwise | §1.1.8 p.14; Table 29-15 p.319; §24.5.2 p.252 |
| 19,22 | ADC6, ADC7 | analog_in | in | -0.5 to VCC+0.5 | ADC-only inputs (no digital function), powered from AVCC; conversion range GND to VREF | §1.1.9 p.14; Table 29-15 p.319; §29.1 p.308 |
| 23-26 | PC0-PC3 | logic_io | io | -0.5 to VCC+0.5 | port C bits 0-3 / ADC0-ADC3; these pins are powered from AVCC, not VCC; otherwise as general I/O | §1.1.7 p.14; §29.1 p.308; Table 30-1 p.322 |
| 29 | PC6 RESET | logic_in | in | -0.5 to 13.0 V abs max | active-low reset (RSTDISBL unprogrammed); 13 V rating is for high-voltage programming; VIL2 0.1 VCC, VIH2 0.9 VCC; pull-up 30-60 kOhm; min reset pulse 2.5 us; as I/O (RSTDISBL programmed) its levels differ from other port C pins | §29.1 p.308; Table 30-1 p.322-323; Table 29-11 p.314; §1.1.5 p.13 |
| 7 | PB6 XTAL1 | analog_in | in | -0.5 to VCC+0.5 | crystal oscillator amplifier input / external clock input per fuses; XTAL1 thresholds VIL1 0.1 VCC, VIH1 0.7 VCC (VCC 2.4-5.5 V); otherwise PB6 GPIO or TOSC1 | §1.1.3 p.13; Table 30-1 p.322; §29.1 p.308 |
| 8 | PB7 XTAL2 | analog_out | out | 0 to VCC | crystal oscillator amplifier output per fuses; otherwise PB7 GPIO or TOSC2; abs max -0.5 to VCC+0.5 | §1.1.3 p.13; §29.1 p.308 |
