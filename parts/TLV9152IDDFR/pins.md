# TLV9152IDDFR — TI dual 4.5 MHz RRIO op amp

- datasheet: datasheet.pdf — TI SBOS986E, revised January 2022
- package: SOT-23-8 (DDF) — same pinout as D (SOIC-8), DGK (VSSOP-8), PW (TSSOP-8); confirmed from the datasheet's own DDF-specific figure, not assumed from the D package
- supply pin: 8 (V+)
- extracted: 2026-09-09

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | OUT A | analog_out | out | V-+50 mV to V+-50 mV at RL 10k, VS 16V (typ; 55 mV max headroom). V-+5 mV to V+-5 mV at RL 10k, VS 2.7V (typ; 12 mV max). Short-circuit ±75 mA typ | rail-to-rail output; no-load headroom 5-10 mV typ/max at VS 16V, 1-6 mV at VS 2.7V; open-loop output impedance 525 Ω at 1 MHz | §6.7 Electrical Characteristics, p.12 |
| 2 | IN A- | analog_in | in | V--0.5V to V++0.5V abs max common-mode; differential VS+0.2V abs max; input current ±10 mA abs max | rail-to-rail input, recommended VCM (V-)-0.1 to (V+)+0.1; input pins diode-clamped to rails, must current-limit if driven >0.5V beyond rail; input bias current ±10 pA typ | §6.1 Absolute Maximum Ratings p.9; §6.7 Electrical Characteristics p.11 |
| 3 | IN A+ | analog_in | in | V--0.5V to V++0.5V abs max common-mode; differential VS+0.2V abs max; input current ±10 mA abs max | rail-to-rail input, recommended VCM (V-)-0.1 to (V+)+0.1; input pins diode-clamped to rails, must current-limit if driven >0.5V beyond rail; input bias current ±10 pA typ | §6.1 Absolute Maximum Ratings p.9; §6.7 Electrical Characteristics p.11 |
| 4 | V- | power_in | in | 0 to 20 V abs max (V+ minus V-) | negative supply rail; 2.7 to 16 V single-supply or ±1.35 to ±8 V split-supply recommended operating; tie to GND in single-supply use | §6.1 Absolute Maximum Ratings p.9; §6.3 Recommended Operating Conditions p.9 |
| 5 | IN B+ | analog_in | in | V--0.5V to V++0.5V abs max common-mode; differential VS+0.2V abs max; input current ±10 mA abs max | rail-to-rail input, recommended VCM (V-)-0.1 to (V+)+0.1; input pins diode-clamped to rails, must current-limit if driven >0.5V beyond rail; input bias current ±10 pA typ | §6.1 Absolute Maximum Ratings p.9; §6.7 Electrical Characteristics p.11 |
| 6 | IN B- | analog_in | in | V--0.5V to V++0.5V abs max common-mode; differential VS+0.2V abs max; input current ±10 mA abs max | rail-to-rail input, recommended VCM (V-)-0.1 to (V+)+0.1; input pins diode-clamped to rails, must current-limit if driven >0.5V beyond rail; input bias current ±10 pA typ | §6.1 Absolute Maximum Ratings p.9; §6.7 Electrical Characteristics p.11 |
| 7 | OUT B | analog_out | out | V-+50 mV to V+-50 mV at RL 10k, VS 16V (typ; 55 mV max headroom). V-+5 mV to V+-5 mV at RL 10k, VS 2.7V (typ; 12 mV max). Short-circuit ±75 mA typ | rail-to-rail output; no-load headroom 5-10 mV typ/max at VS 16V, 1-6 mV at VS 2.7V; open-loop output impedance 525 Ω at 1 MHz | §6.7 Electrical Characteristics, p.12 |
| 8 | V+ | power_in | in | 0 to 20 V abs max (V+ minus V-) | positive supply rail; 2.7 to 16 V single-supply or ±1.35 to ±8 V split-supply recommended operating | §6.1 Absolute Maximum Ratings p.9; §6.3 Recommended Operating Conditions p.9 |
