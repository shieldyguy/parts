# LMR51625XDDCR — 4.3 V–60 V input, 2.5 A synchronous buck, adjustable 0.8 V–30 V, 400 kHz, PFM at light load with spread spectrum (SOT-23-THN, DDC)

- datasheet: datasheet.pdf — Texas Instruments SLUSF64B, August 2024, revised January 2025 (LMR51625, LMR51635)
- package: DDC (SOT-23-THN, 6 pins, 2.9 mm × 2.8 mm), no thermal pad; pin numbers from Figure 5-1 and Table 5-1, p.3. JLC's symbol for C44750835 (package TSOT-23-6) numbers the pins the same way
- supply pin: 3 (VIN)
- extracted: 2026-12-27, by Claude from the datasheet; not measured.

Recommended operating conditions (§6.3, p.4): VIN 4.3 to 60 V; EN 0 to VIN; FB 0 to 4.5 V;
VOUT 0.8 to 30 V, never below 0 V; IOUT 2.5 A for the LMR51625, derated at high switching
frequency or ambient; TJ -40 to 150 °C. Absolute maximum (§6.1, p.4): VIN -0.3 to 63 V; EN -0.3
to VIN + 0.3 V; FB -0.3 to 5.5 V; SW -0.3 to 63 V, -3.5 to 65 V for under 10 ns; CB to SW -0.3 to
5.5 V; TJ -40 to 150 °C; Tstg -55 to 150 °C. ESD HBM ±1500 V, CDM ±750 V (§6.2, p.4). Quiescent
26 µA typ, 46 max, non-switching (PFM variant); 29 µA typ in regulation at 24 V in, 3.3 V out, no
load, RFBT 1 MΩ; shutdown 2 µA typ (p.5). Switching 360/400/440 kHz for the X version at 24 V in;
spread ±8.5 % about the centre on the PFM option (p.5). Minimum on time 70 ns, minimum off time
200 ns, maximum on time 5 µs, all typ (p.6); past either minimum the frequency folds back, as low
as about 190 kHz near dropout (§7.3.4, p.12–13). Soft start 4 ms typ, internal; current-limit
blanking 8 ms typ at power-up (p.5; §7.3.7, p.14). Thermal shutdown 165 °C typ, 20 °C hysteresis,
restart below 145 °C (p.6; §7.3.8, p.14).

Light load, this X part (PFM): below half the ripple current it runs discontinuous (low-side off at
0 A, IZC), and once a pulse would fall under the minimum on time or the minimum peak current,
600 mA typ for the LMR51625, the frequency drops (PFM) (§7.4.4, p.15). Current limits, 2.5 A
version: high-side peak 2.9/3.7/4.5 A, low-side valley 2.3/2.8/3.3 A; the output they allow is
(ILS + ISC) / 2 (Eq. 6, p.14). The -2 A negative limit is the FPWM option's only (p.6). Below 40 %
of VREF (VHICCUP 0.32 V) with the valley limit hit for 64 cycles it goes to hiccup, off 85 ms typ
between tries (p.6; §7.3.6, p.14).

Option letters, from the device comparison table (§4, p.3), the package information (p.1) and the
Package Option Addendum (p.27): LMR516**2**5 is the 2.5 A part (LMR516**3**5 is 3.5 A); **X** is
400 kHz, **Y** is 1100 kHz; no letter after X or Y is the PFM version with spread spectrum, **F**
(XF, YF) is forced PWM without spread spectrum; **DDC** is the SOT-23-THN 6-pin package; **R** is
the 3000-piece large reel. All eight are adjustable. TI's marking for this part is 625X; the .A
orderable is the same part. JLC's spec table for C44750835 (400 kHz, 4.3–60 V, 0.8–30 V, 2.5 A,
26 µA, spread spectrum) agrees with the X row.

Typical components for the LMR51625 (Table 8-1, p.16; COUT after derating, ceramic, CFF open,
RFBB 10.2 kΩ): 400 kHz, 3.3 V: 10 µH, 2 × 33 µF/10 V, RFBT 31.6 kΩ; 5 V: 15 µH, 2 × 22 µF/16 V,
53.6 kΩ; 12 V: 22 µH, 22 µF/35 V, 143 kΩ. Inductor ripple 20 % to 60 % of maximum IOUT, saturation
above the peak current limit (§8.2.2.4, p.18). Input: 2.2 µF or more X5R/X7R rated above the
maximum input (twice it recommended for derating) plus 0.1 µF at the pins (§8.2.2.6, p.19).

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | FB | analog_in | in | Abs max -0.3 to 5.5 V; recommended 0 to 4.5 V | Regulates to 0.792/0.8/0.808 V over TJ -40 to 150 °C; leakage 0.2 nA typ. RFBT = (VOUT - 0.8 V) / 0.8 V × RFBB (Eq. 1). §7.3.2 gives the recommended RFBT range as 10 kΩ to 100 kΩ, never over 1 MΩ, yet its own Table 8-1 uses 143 kΩ for 12 V; the examples use RFBB 10.2 kΩ. Never short to ground in operation. Under 0.32 V (40 % of VREF) with the valley limit hit for 64 cycles it hiccups. The divider sits close to this pin | Table 5-1 p.3; §6.1, §6.3 p.4; §6.5 p.5–6; §7.3.2 p.11–12; §7.3.6 p.14; §8.4.1.2 p.23 |
| 2 | EN | analog_in | in | Abs max -0.3 V to VIN + 0.3 V; recommended 0 to VIN | Precision enable. Rising 1.103/1.226/1.349 V to switch, falling 0.887/0.985/1.084 V to stop; hysteresis 0.241 V typ. Above the rising threshold it sources 10 nA typ, 50 nA max. No internal pull: do not float, an open pin is undefined. May be tied straight to VIN anywhere up to 60 V (Table 5-1, §7.3.3, §7.4.2; Figure 8-1 ties it to a 24 V VIN), since its limit follows VIN. TI does not recommend driving EN while VIN is 0 V. A divider from VIN sets a system UVLO: VIN_RISING = 1.226 V × (RENT + RENB) / RENB (Eq. 13–15) | Table 5-1 p.3; §6.1, §6.3 p.4; §6.5 p.5; §7.3.3 p.12; §7.4.1–7.4.2 p.15; §8.2.2.8 p.19–20 |
| 3 | VIN | power_in | in | Abs max -0.3 to 63 V; recommended 4.3 to 60 V | Supply of the internal bias LDO and drain of the high-side FET. UVLO rising 4.0 V typ, 4.25 max; falling 3.8 V typ; hysteresis 0.2 V. Quiescent 26 µA typ non-switching; shutdown 2 µA typ. 2.2 µF or more ceramic and 0.1 µF straight across VIN and GND | Table 5-1 p.3; §6.1, §6.3 p.4; §6.5 p.5; §8.2.2.6 p.19; §8.4.1 p.22 |
| 4 | GND | ground | - | 0 V | Power ground, source of the low-side FET. The path to CIN as short as possible; the package sheds heat through all pins, so wide copper with vias to inner ground | Table 5-1 p.3; §8.4.1 p.22 |
| 5 | SW | power_out | out | Abs max -0.3 to 63 V; -3.5 to 65 V for under 10 ns | Switch node: source of the high-side FET (85 mΩ typ), drain of the low-side FET (45 mΩ typ); the inductor and CBOOT's low end. High-side peak limit 2.9/3.7/4.5 A, low-side valley 2.3/2.8/3.3 A (2.5 A version). Short and only as wide as the current needs | Table 5-1 p.3; §6.1 p.4; §6.5 p.5–6; §8.4.1.1 p.22 |
| 6 | CB | power_in | in | CB to SW: abs max -0.3 to 5.5 V | Bootstrap supply of the high-side gate drive: 0.1 µF ceramic X7R or X5R, rated 16 V or more, from CB to SW. Required in every design | Table 5-1 p.3; §6.1 p.4; §7.3.5 p.13; §8.2.2.7 p.19 |

## Absolute maximum ratings

Over junction temperature -40 to 150 °C (§6.1, p.4).

- VIN to GND — -0.3 V to 63 V
- EN to GND — -0.3 V to VIN + 0.3 V
- FB to GND — -0.3 V to 5.5 V
- SW to GND — -0.3 V to 63 V; -3.5 V to 65 V for a transient under 10 ns
- CB to SW — -0.3 V to 5.5 V
- TJ — -40 to 150 °C, also the recommended ceiling (§6.3)
- Tstg — -55 to 150 °C

## Thermal

RθJA 105.2 °C/W on the JEDEC board, which §6.4 says is not for design; 48.5 °C/W effective on
TI's 4-layer EVM; RθJC(top) 49.8, RθJB 24.1, ψJT 6.2, ψJB 23.9 °C/W (§6.4, p.5).
