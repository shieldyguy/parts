# BQ24072RGTR — TI 1.5 A single-cell Li-ion linear charger with power path, OUT tracks VBAT + 225 mV, TD pin, VQFN-16 3x3

- datasheet: datasheet.pdf — TI SLUS810I, September 2008, revised January 2014 (bq24072/3/4/5/9; https://www.ti.com/lit/ds/symlink/bq24072.pdf);
  page numbers are the printed ones
- package: QFN-16_L3.0-W3.0-P0.50-TL-EP as filed, TI's VQFN-16 (RGT) 3 x 3 mm, 0.5 mm pitch, thermal pad numbered 17. Pinout p.6-7. Same pins and pads as
  BQ24073RGTR (C15220) and BQ24075RGTR (pin 15 is SYSOFF there, TD here). The filed land is EasyEDA's with a
  1.6 mm pad; the '73's is 1.7 mm: the pin pads sit on the same spots.
- supply pin: 13 (IN)
- extracted: 2026-12-03

Drafted by Claude from the datasheet, 2026-12-03 (battery-5v-bq2407x).

What makes the '72 the '72 (ordering table p.2, EC p.4): OUT regulates to VBAT + 225 mV (150 to 270 mV) when a
source is in and VBAT is 3.2 V or more, and to 3.4 V (3.3 to 3.5) below that; with a full cell, 4.23 + 0.27 =
4.5 V at most. The '73 holds 4.4 V (4.3 to 4.5) instead. Both: VBAT(REG) 4.16 / 4.20 / 4.23 V, OVP 6.4 to 6.8 V,
TD on pin 15.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | TS | analog_in | in | -0.3 to 7 V abs max | NTC input, 75 uA (72-78) sourced; charging held between VHOT 0.30 V and VCOLD 2.1 V (0 to 50 C with a 10k type-2 NTC). No NTC: 10k fixed to VSS. Open TS disables the check **only with TD high** (VDIS(TS) = VIN - 200 mV, '72/'73 only); with TD low an open TS reads cold and charging stops | p.2; p.5; p.6; p.24; p.27 |
| 2, 3 | BAT | passive | inout | -0.3 to 5 V abs max | cell positive; 4.7 to 47 uF ceramic to VSS. Charge 1.5 A max, discharge 4.5 A recommended (5 A abs). Sleep current into BAT 6.5 uA max (85 C, no input) | p.2; p.3; p.4; p.6 |
| 4 | CE# | logic_in | in | -0.3 to 7 V abs max | low = charge, high = charger standby: OUT stays up and supplement still works. ~285k pull-down inside; TI: do not leave unconnected. Toggling CE clears a safety-timer fault | p.2; p.6; p.25 |
| 5 | EN2 | logic_in | in | -0.3 to 7 V abs max | with EN1, the input limit (Table 1 p.7): 00 = 90-100 mA, 01 (EN1 high) = 450-500 mA, 10 (EN2 high) = KILIM/RILIM, 11 = suspend (50 uA max from IN at 6 V). ~285k pull-down inside; TI: do not leave unconnected | p.4; p.6; p.7 |
| 6 | EN1 | logic_in | in | -0.3 to 7 V abs max | see EN2 | p.4; p.6; p.7 |
| 7 | PGOOD# | logic_od | out | -0.3 to 7 V abs max; 15 mA sink abs max | open drain, low while VBAT + VIN(DT) < VIN < VOVP (VIN(DT) 55-130 mV), 1.2 ms deglitch; pull up 1k-100k to a logic rail | p.2; p.4; p.6; p.25 |
| 8 | VSS | ground | - | 0 V | ground; join the thermal pad | p.6 |
| 9 | CHG# | logic_od | out | -0.3 to 7 V abs max; 15 mA sink abs max | open drain, low while the first charge cycle runs; open when done, disabled or no input; flashes about 2 Hz on a timer fault. Refresh charges leave it open | p.2; p.6; p.25 |
| 10, 11 | OUT | power_out | out | -0.3 to 7 V abs max; 4.5 A recommended, 5 A abs | system rail; 4.7 to 47 uF ceramic to VSS. From IN: VBAT + 225 mV (above), 300-475 mV drop at 1 A. From the cell: VBAT less 50-100 mV at 1 A. Supplement below VBAT - 40 mV; with no input or in supplement, OUT more than 250 mV (200-300) under BAT for 250 us is a short: off 60 ms, retry | p.2; p.3; p.4; p.6; p.19; p.21 |
| 12 | ILIM | analog_in | - | -0.3 to 7 V abs max | 1.1k to 8k to VSS sets the EN2-high limit, KILIM 1500 / 1610 / 1720 A.ohm (0.5 to 1.5 A). Open: no charging | p.3; p.4; p.6 |
| 13 | IN | power_in | in | -0.3 to 28 V abs max; 4.35 to 6.4 V operating; 1.5 A recommended, 1.6 A abs | USB or adapter; 1 to 10 uF to VSS. UVLO 3.2-3.4 V; OVP 6.4-6.8 V (survives to 26-28 V, operation stops). VIN-DPM 4.35-4.63 V in USB100/500 modes. 1.5 mA active | p.2; p.3; p.4; p.6 |
| 14 | TMR | analog_in | - | -0.3 to 7 V abs max | open: precharge 24-36 min, fast charge 4-6 h; 18k to 72k to VSS: tPRECHG = KTMR x R, tMAXCHG = 10 x KTMR x R, KTMR 36 / 48 / 60 s per kohm; VSS: timers off. Timers slow with the charge current in DPPM, VIN-DPM and thermal regulation | p.3; p.5; p.7; p.24-25 |
| 15 | TD | logic_in | in | -0.3 to 7 V abs max | low = termination on (ITERM 9-11 % of ICHG, 2.7-4 % in USB100); high = no termination, no timers, and TS disabled if TS is open. Read at start-up only. ~285k pull-down inside; TI: do not leave unconnected. Termination is suspended in DPPM and in supplement | p.5; p.7; p.19; p.24 |
| 16 | ISET | analog_in | - | -0.3 to 7 V abs max | 590 ohm to 5.9k to VSS: ICHG = KISET/RISET, KISET 797 / 890 / 975 A.ohm; precharge KPRECHG 70 / 88 / 106 A.ohm. Open: no charging. 1 % resistor | p.3; p.5; p.7 |
| 17 | EPAD | ground | - | 0 V | thermal pad, tied to VSS inside; solder to ground with vias. RthJA 39.47 C/W (JEDEC high-K, 2x3 vias). Thermal regulation at TJ 125 C trims the charge current; shutdown 155 C | p.3; p.5; p.7; p.31 |

Layout (p.31): IN and OUT caps hard on their pins and the thermal pad; the charge and discharge paths kept apart
from the small-signal ground, one point where they meet.
