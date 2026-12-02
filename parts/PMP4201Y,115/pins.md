# PMP4201Y,115 — Nexperia (ex-NXP) matched dual NPN, 45 V, SOT-363 (SC-88)

- datasheet: datasheet.pdf — PMP4201V; PMP4201G; PMP4201Y, Rev. 04, 28 August 2009 (NXP Semiconductors branding; the copy JLC hosts for C552999)
- package: SOT363 (SC-88). Table 3 "Pinning", SOT666; SOT363 (p.2): 1 base TR1, 2 base TR2, 3 collector TR2, 4 emitter TR2, 5 emitter TR1, 6 collector TR1. Transistors fully isolated internally (p.1). Checked against part.json pin by pin: 1 B1, 2 B2, 3 C2, 4 E2, 5 E1, 6 C1, no disagreement. Unit split (part.json `units`): A = TR1 = B1/C1/E1 (pins 1/6/5), B = TR2 = B2/C2/E2 (pins 2/3/4).
- supply pin: none
- extracted: 2026-12-02

Drafted by Claude from the datasheet, 2026-12-02; Chris to ratify.

Gain and matching, as the sheet states them (Table 8, Tamb = 25 °C, p.4-5; unit prefixes read off the page image):
- hFE 250 typical (no min, no max) at VCE = 5 V, IC = 10 µA (p.4)
- hFE 200 min, 290 typ, 450 max at VCE = 5 V, IC = 2 mA (p.4). The sheet names no hFE group letter; this one range is the part's.
- hFE1/hFE2 0.98 min, 1 typ (no max) at VCE = 5 V, IC = 2 mA, the smaller value as numerator (per device, p.5; also p.2)
- VBE1 - VBE2 2 mV max (no typ) at VCE = 5 V, IC = 2 mA, the smaller subtracted from the larger (per device, p.5; also p.2). That is the only current either match is given at.
- VBE 610 / 660 / 710 mV min/typ/max at VCE = 5 V, IC = 2 mA; 770 mV max at VCE = 5 V, IC = 10 mA; falls about 2 mV/K (p.5)

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | B1 | analog_in | in | 6 V abs max reverse E-B (VEBO, open collector); IEBO 100 nA max at VEB = 5 V | TR1 base. VBEsat 760 mV typ at IC = 10 mA, IB = 0.5 mA; 910 mV typ at IC = 100 mA, IB = 5 mA. Gain and matching above | abs max p.3; elec char p.4-5 |
| 2 | B2 | analog_in | in | as pin 1 | TR2 base | abs max p.3; elec char p.4-5 |
| 3 | C2 | passive | - | 45 V abs max (VCEO, open base), 50 V (VCBO, open emitter); 100 mA continuous, 200 mA peak (single pulse, tp <= 1 ms) | TR2 collector. Ptot 200 mW per transistor, 300 mW per device (Tamb <= 25 °C, FR4 standard footprint); Rth(j-a) 625 K/W per transistor, 416 K/W per device. VCEsat 200 mV max at IC = 10 mA, IB = 0.5 mA; 400 mV max at IC = 100 mA, IB = 5 mA. ICBO 15 nA max at VCB = 30 V (5 µA max at Tj = 150 °C). Cc 1.5 pF max at VCB = 10 V, 1 MHz. fT 100 min, 250 typ MHz at VCE = 5 V, IC = 10 mA | abs max p.3; thermal p.4; elec char p.4-5 |
| 4 | E2 | passive | - | 45 V abs max C-to-E; 6 V abs max reverse E-to-B | TR2 emitter. Ce 11 pF typ at VEB = 0.5 V, 1 MHz | abs max p.3; elec char p.5 |
| 5 | E1 | passive | - | as pin 4 | TR1 emitter | abs max p.3 |
| 6 | C1 | passive | - | as pin 3 | TR1 collector | abs max p.3; thermal p.4; elec char p.4-5 |

Temperature: Tj 150 °C max; Tamb -65 to +150 °C; Tstg -65 to +150 °C (p.3).
