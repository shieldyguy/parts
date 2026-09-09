# MMBT3904(RANGE:100-300) — CJ/JSCJ NPN switching transistor, SOT-23, hFE 100-300 bin

- datasheet: datasheet.pdf — Jiangsu Changjing Electronics Technology Co., Ltd (JSCJ) Rev. - 2.1
  (no revision date printed in the document)
- package: SOT-23 (3-pin). Datasheet's package drawing (p.1, top right) marks 1. BASE, 2. EMITTER,
  3. COLLECTOR. Checked against part.json pin by pin: 1 B, 2 E, 3 C — matches exactly, no
  disagreement.
- supply pin: none (three-terminal transistor, no dedicated supply pin)
- extracted: 2026-09-09

Drafted by Claude from the datasheet, 2026-09-09; Chris to ratify.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B | analog_in | in | 6 V abs max reverse E-B | VEBO 6.0 V abs max; V(BR)EBO 6 V min (IE=10 uA, IC=0). Circuit use: base driven from op-amp output through 10k series R, with 10k base-emitter bleed resistor | Maximum ratings table p.1; electrical characteristics table p.1 |
| 2 | E | passive | - | 40 V abs max E-to-C, 6 V abs max reverse E-to-B | VCEO 40 V abs max; VEBO 6.0 V abs max. Circuit use: emitter to GND | Maximum ratings table p.1 |
| 3 | C | passive | - | 40 V abs max, 200 mA | VCEO 40 V abs max; VCBO 60 V abs max; IC 200 mA abs max; PC 200 mW (Ta=25C, device rating; derates to 0 at Tj=150C per PC-Ta chart p.2, consistent with RthJA 625 C/W); V(BR)CEO 40 V min (IC=1mA, IB=0); V(BR)CBO 60 V min (IC=10uA, IE=0); VCE(sat) 0.3 V max at IC=50mA, IB=5mA; hFE(1) 100-300 (min-max) at VCE=1V, IC=10mA — this is the RANGE:100-300 bin (Classification table p.1: L rank 100-200, H rank 200-300, both covered by this part number); hFE(2) 60 min at VCE=1V, IC=50mA; hFE(3) 30 min at VCE=1V, IC=100mA; fT 300 MHz min at VCE=20V, IC=10mA, f=100MHz. Circuit use: collector to 0-10V dimming terminal through 100R | Maximum ratings table p.1; electrical characteristics table p.1; hFE classification table p.1; PC-Ta chart p.2 |
