# MMBT2222A — HJC NPN switching transistor, SOT-23, 40 V VCEO / 0.6 A IC

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng Technology Co., Ltd (HJC), Rev 2.0 (footer,
  all 3 pages). Page 1's header block also prints a stray "Rev:1.0" line above the features list —
  looks like a leftover artifact from a prior revision's layout, not a second stated revision;
  treating Rev 2.0 (the footer on every page) as the datasheet's revision.
- package: SOT-23 (3-pin, package code R1 per Ordering Information p.2)
- supply pin: none (three-terminal transistor, no dedicated supply pin)
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B | analog_in | in | 6 V abs max | VEBO 6.0 V abs max (reverse); V(BR)EBO 6.0 V min at IE=10uA, IC=0. Circuit use: driven from an op-amp output through a 10k series resistor, with a 10k base-emitter bleed resistor to the grounded emitter. hFE (DC current gain): 40 min at IC=0.1mA/VCE=10V; 100-300 at IC=150mA/VCE=10V (device is unbinned — datasheet's hFE classification table splits this into rank L 100-200 and rank H 200-300, and MMBT2222A covers the full 100-300 span, not a single bin); 42 min at IC=500mA/VCE=10V. VBE(sat) 2.0 V max at IC=500mA,IB=50mA; 1.2 V max at IC=150mA,IB=15mA. IEBO leakage 0.1 uA max at VEB=3.0V, IC=0 | Maximum Ratings table p.1; Electrical Characteristics table p.1; Classification of hFE table p.2 |
| 2 | E | passive | - | 0.6 A abs max | IC (collector current) abs max 0.6 A — the datasheet gives one current rating, no separate IE spec and no distinct pulse/peak current rating (continuous abs max only); emitter carries essentially the same current as the collector. VEBO 6.0 V abs max, same junction as pin 1's reverse limit. Circuit use: tied directly to GND. Switching times (VCC=30V, IC=150mA, IB1=IB2=15mA): td 10ns max, tr 25ns max, ts 225ns max, tf 60ns max | Maximum Ratings table p.1; Electrical Characteristics table p.1 |
| 3 | C | passive | - | 40 V abs max | VCEO 40 V abs max; V(BR)CEO 40 V min at IC=10mA, IB=0. VCBO 75 V abs max (collector-base); V(BR)CBO 75 V min at IC=10uA, IE=0. PC 300 mW abs max at Ta=25C (RthJ-A 417 C/W, continuous DC rating — not derated for a us-scale pulse). ICBO leakage 0.01 uA max at VCB=60V, IE=0; ICEX 0.01 uA max at VCE=30V, VEB(off)=3.0V. VCE(sat) 0.3 V max at IC=150mA/IB=15mA, 1.0 V max at IC=500mA/IB=50mA (no exact datasheet point at 240mA; interpolates between these two). fT 300 MHz min at IC=20mA, VCE=20V, f=100MHz. Circuit use: to the dimming output terminal through a 100R series resistor; 24.4 V TVS clamp on that terminal sits well inside the 40 V VCEO abs max, and the 240 mA / 10-1000us pulse is well inside the 0.6 A continuous IC abs max | Maximum Ratings table p.1; Electrical Characteristics table p.1; Small-signal Characteristics table p.2 |

`*` — none; all three pins are listed above.

**Pin numbering check**: datasheet Function Diagram (p.1) marks 1. BASE, 2. EMITTER,
3. COLLECTOR (matching the package outline: pin 1 lower-left, pin 2 lower-right, pin 3 top).
Filed part.json symbol numbers pins 1 B, 2 E, 3 C — matches exactly, no disagreement.
