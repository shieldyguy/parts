# SS56B — 60 V 5 A surface-mount Schottky barrier rectifier (SMB)

- datasheet: datasheet.pdf — Zhuhai Hongjiacheng Technology, Rev 2.0 (no date printed), family datasheet SS52B THRU SS520B
- package: SMB (DO-214AA), 2-pin — footprint SMB_L4.6-W3.6-LS5.3-RD
- extracted: 2026-09-15

Polarity is assigned on p.1, not inferred. The Function Diagram (p.1) draws the
package with terminal 1 at the left and terminal 2 at the right, the cathode
band inside the left end, and the diode symbol beside it with the bar at the
left. Mechanical Data (p.1) states "Polarity: Cathode line denotes the cathode
end", and the Package Outline Dimensions drawing (p.3) arrows "Cathode Band" to
that same left-end line. Pin 1 is the banded end: the cathode. The filed
part.json symbol agrees (pin 1 K, pin 2 A).

SS52B THRU SS520B is a nine-part family on one set of tables; every row below
reads the SS56B column, and the family columns differ.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | Cathode | passive | - | 60 V abs max reverse | banded end; VRRM 60 V, VDC 60 V, VRMS 42 V rms (§Maximum Ratings p.1); leakage IR 0.2 mA max at 60 V 25 °C, 10 mA max at 100 °C (§Electrical Characteristics p.2) | §Maximum Ratings p.1, SS56B column; §Electrical Characteristics p.2 |
| 2 | Anode | passive | - | 60 V abs max reverse | VF 0.70 V max at IF 5.0 A (§Electrical Characteristics p.2); IF(AV) 5.0 A average forward at lead temperature, derates per Fig.1 p.2; IFSM 120 A 8.3 ms half-sine (§Maximum Ratings p.1); CJ 300 pF typ at 4 V 1 MHz (§Electrical Characteristics p.2) | §Maximum Ratings p.1, SS56B column; §Electrical Characteristics p.2 |

Junction -55 to +150 °C, storage -55 to +150 °C, RθJ-A 60 °C/W, RθJ-L 22 °C/W
(§Maximum Ratings p.1). The junction cell is merged across SS55B-SS520B; the
-55 to +125 °C cell beside it covers SS52B-SS54B only.
