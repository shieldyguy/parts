# 2N7002,215 — Nexperia 60 V 300 mA N-channel trench MOSFET, SOT-23

- datasheet: datasheet.pdf — Nexperia 2N7002, 60 V 300 mA N-channel Trench MOSFET (2017)
- package: SOT-23 (TO-236AB)
- supply pin: none
- extracted: 2026-12-21

Drafted by Claude from the datasheet, 2026-12-21. Pinout (1 G, 2 S, 3 D) matches the filed symbol and footprint. JLC agrees.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | G | analog_in | in | -30 to 30 V abs max | gate; VGS +-30 V, VGSM +-40 V pulsed (tp 50 us, duty 0.25); VGSth 1 to 2.5 V at 0.25 mA; IGSS 100 nA max at 15 V; Ciss 31 pF typ, 50 max | Pinning p.1; Limiting values p.2; Characteristics p.5 |
| 3 | D | passive | - | 60 V abs max | drain; VDS 60 V; ID 300 mA at Tsp 25 C (190 mA at 100 C), IDM 1.2 A; RDSon 5 ohm max at VGS 10 V, 5.3 ohm max at 4.5 V; IDSS 1 uA max at 48 V | Pinning p.1; Limiting values p.2; Characteristics p.5 |
| 2 | S | passive | - | - | source; body diode IS 300 mA, ISM 1.2 A, VSD 1.5 V max at 300 mA | Pinning p.1; Limiting values p.2; Characteristics p.5 |

Ptot 0.83 W at Tsp 25 C; Rth(j-a) 350 K/W on a PCB; Tj -65 to 150 C (p.2, p.4).
