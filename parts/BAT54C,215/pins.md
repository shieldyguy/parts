# BAT54C,215 — 30 V, 200 mA Schottky pair, common cathode, SOT-23 (Nexperia)

- datasheet: datasheet.pdf — Nexperia BAT54C product data sheet, 2022 (LCSC copy, C37704)
- package: SOT-23, 3 pins. Pinning table p.1: pin 1 is the anode of diode 1, pin 2 the anode of
  diode 2, pin 3 the common cathode. The filed symbol (C37704) draws the same.
- extracted: 2026-12-11

Drafted by Claude from the datasheet, 2026-12-11.

Sources: "LV p.2" = Limiting values table p.2; "CH p.3" = Characteristics table p.3;
"PIN p.1" = Pinning information p.1; "Fig.2 p.3" = reverse current against reverse voltage.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 3 | K | passive | - | 30 V max reverse from either anode (VR) | common cathode of both diodes. IF 200 mA per diode at 25 C, IFRM 300 mA, IFSM 600 mA (under 10 ms) | PIN p.1; LV p.2 |
| 1 | A1 | passive | - | 30 V max reverse (VR) | VF max 240 mV at 0.1 mA, 320 mV at 1 mA, 400 mV at 10 mA, 500 mV at 30 mA, 800 mV at 100 mA; IR 2 uA max at VR 25 V, 25 C, rising steeply with temperature (Fig.2); Cd 10 pF max at 1 V; trr 5 ns max | PIN p.1; CH p.3; Fig.2 p.3 |
| 2 | A2 | passive | - | 30 V max reverse (VR) | the second diode, same figures as A1 | PIN p.1; CH p.3 |

Ptot 250 mW for the package at 25 C, Rth(j-a) 500 K/W, Tj 150 C max, ambient -55 to +150 C,
storage -65 to +150 C (LV p.2).
