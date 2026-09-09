# XL1509-5.0E1 — 2A, 150 kHz, 40 V fixed-5V buck converter (SOP-8)

- datasheet: datasheet.pdf — XLSEMI XL1509, Rev 2.0 (no revision date printed in the PDF)
- package: SOIC-8_L5.0-W4.0-P1.27-LS6.0-BL (datasheet calls it SOP-8/SOIC-8)
- supply pin: 1 (VIN)
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|----------------|-------|--------|
| 1 | VIN | power_in | in | -0.3 to 45 abs max; 4.5 to 40 operating | bypass to GND with a suitably large cap near pin 1 and pins 5-8 | Abs Max Ratings p.5; Table 1 Pin Description p.2; DC Parameters p.7 |
| 2 | OUTPUT | power_out | out | -0.3 to VIN abs max | switch node (SW); internal power transistor to VIN when on, external Schottky freewheels it toward GND when off; VCE(sat) 1.2 V typ / 1.4 V max at Iout=2A, VFB=0; switch current limit IL 4 A typ | Abs Max Ratings p.5; DC Parameters (Output Saturation Voltage, Switch Current Limit) p.7 |
| 3 | FEEDBACK | analog_in | in | -0.3 to VIN abs max | tied directly to VOUT for the fixed 5.0 version (no external divider) per Fig.6/7 typical application circuits — the divider that sets the 1.23 V reference against 5 V is internal; regulated VOUT 4.8-5.2 V (typ 5.0 V) at Vin=7-40 V, Iload=0.2-2 A; internal reference 1.23 V | Abs Max Ratings p.5; Pin Description Table 1 p.2; Fig.6/Fig.7 typical circuits p.11; XL1509-5.0 Electrical Characteristics p.6 |
| 4 | ON/OFF | logic_in | in | -0.3 to VIN abs max | enable, active LOW: drive low to turn regulator ON, high to turn OFF; floating defaults to ON (Pin Description Table 1, p.2); threshold High(OFF) 1.4 V typ, Low(ON) 0.8 V typ; input leakage 5 uA typ/15 uA max at VON/OFF=2.5V (OFF), 0.2 uA typ/5 uA max at VON/OFF=0.5V (ON) | Abs Max Ratings p.5; Pin Description Table 1 p.2; DC Parameters (ON/OFF Pin Threshold, ON/OFF Pin Input Leakage Current) p.7 |
| 5-8 | GND | ground | - | 0 V reference | route outside the Schottky-diode-to-COUT ground path to keep switching current spikes out of the IC's ground | Pin Description Table 1 p.2 |

## Numbering check

Symbol in part.json matches the datasheet exactly: 1 VIN, 2 OUTPUT, 3 FB,
4 ON/OFF, 5-8 GND (Pin Configuration / Table 1 Pin Description, p.2). No
symbol/datasheet disagreement.

**Flag for the board, not silently fixed here:** the ON/OFF pin is 4, not
5 — pins 5-8 are GND. If the schematic's net assignment ties pins 4-8 all
to the same GND net, the true ON/OFF pin (4) lands on GND along with the
true GND pins, which does force the regulator on (ON/OFF driven LOW = ON,
Pin Description Table 1 p.2; DC Parameters p.7). So a net tying 4-8 to GND
works electrically even if a design note mislabels pin 5 as ON/OFF — but
the label is wrong and should be corrected before the label propagates
into a future board that doesn't also lump pin 4 into the same net.

## Output capacitor for the design described in the task

XLSEMI's own design-procedure table for the fixed-output family (XL1509
Series Buck Regulator Design Procedure — Fixed Output, p.9), at 5 V
output, 2 A load, 40 V max input, calls for L1=68 uH and COUT ranging
100-270 uF (100 uF/10V AVX TPS SMD tantalum being the smallest listed;
through-hole electrolytic options run 180 uF). Both the 3.3V, 5V, 12V,
and ADJ typical-application figures (Figs.4, 6-9) all use a 180 uF or
larger electrolytic/tantalum COUT, never a small ceramic. A 10 uF
ceramic output cap, as described in the task, is well below every value
XLSEMI validated for stability/transient response with this part's
internal compensation — worth a bench check (load-transient response,
output ripple, and loop stability) before treating it as final.
