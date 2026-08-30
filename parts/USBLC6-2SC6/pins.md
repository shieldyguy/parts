# USBLC6-2SC6 — ST two-line USB ESD clamp with VBUS protection, SOT23-6L

- datasheet: datasheet.pdf — ST USBLC6-2, DocID11265 Rev 5, October 2011 (LCSC copy)
- package: SOT23-6L. Pin numbers are the functional diagram, Figure 1 p.1: 1 I/O1, 2 GND,
  3 I/O2, 4 I/O2, 5 VBUS, 6 I/O1. Pins 1/6 are one line and 3/4 the other, so a data line
  passes straight through the package.
- supply pin: 5 (VBUS)
- extracted: 2026-08-30

Drafted by Claude from the datasheet, 2026-08-30; Chris to ratify.

Not a load and not a source: the I/O lines are steering diodes to VBUS and GND, VBUS to
GND is the Transil. A line is clamped at VBUS + VF (about 1.1 V) on a positive surge and
at -VF below ground; the chip itself has no rail limit except the Transil breakdown.
Sources: "DS Table 1 p.2" = absolute ratings; "DS Table 2 p.2" = electrical characteristics.

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 5 | VBUS | power_in | in | 0 to 5.25 V working | VRM 5.25 V (leakage 150 nA max there); Transil breakdown VBR 6 V min at 1 mA; clamps at 12 V (1 A) / 17 V (5 A, 8/20 us) | DS Table 2 p.2 |
| 2 | GND | ground | - | 0 V reference | | DS Fig 1 p.1 |
| 1,6 | I/O1 | logic_io | io | -1.1 to VBUS+1.1 V working | steering diodes: line held between GND-VF and VBUS+VF (VF 1.1 V max at 10 mA); 3.5 pF max to GND, 1.7 pF max line to line, USB FS/HS fine | DS Table 2 p.2 |
| 3,4 | I/O2 | logic_io | io | -1.1 to VBUS+1.1 V working | same as I/O1 | DS Table 2 p.2 |
