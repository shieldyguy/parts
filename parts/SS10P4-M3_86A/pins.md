# SS10P4-M3/86A — 40 V, 10 A high current density surface-mount Schottky barrier rectifier (eSMP, SMPC/TO-277A)

- datasheet: datasheet.pdf — Vishay DOC88983, revised 24-Apr-2020
- package: SMPC (TO-277A), eSMP series, 3-pad (2 anode pads + 1 cathode tab)
- extracted: 2026-08-04

Pinout note: the datasheet's own pin diagram (p.1, repeated in the package
outline on p.4) shows the SMPC(TO-277A) footprint as a single large cathode
tab marked "K" plus two smaller leads on the opposite edge marked "Anode 1"
and "Anode 2", numbered "2  1" beneath the tab in the outline drawing. The
netlist's pins 1 and 2 are those two anode leads (same net, doubled for
thermal/mechanical robustness, not two different anodes); pin 3 is the
cathode tab (K) by elimination — the datasheet never numbers the tab itself,
only labels it "K". This is a rectifier used for a charge pump, so getting
anode/cathode backwards matters: **pins 1 and 2 are the anode, pin 3 is the
cathode.**

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1,2 | Anode | passive | - | VF = 0.48 V typ / 0.56 V max @ IF = 10 A, TA = 25 °C (0.41 V typ @ IF = 5 A) | doubled anode lead, same net; SS10P4 device marking code S104 | p.1 pin diagram & Primary Characteristics table; §Electrical Characteristics p.2 |
| 3 | Cathode (K) | passive | - | VRRM = 40 V abs max repetitive reverse voltage | large tab lead, best thermal path; also carries IF(AV) = 10 A, IFSM = 280 A (10 ms surge) | p.1 pin diagram & §Maximum Ratings table p.1 |
