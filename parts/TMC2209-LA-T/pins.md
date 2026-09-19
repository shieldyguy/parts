# TMC2209-LA-T — 2-phase stepper driver, StallGuard4, single-wire UART

- datasheet: datasheet.pdf — Trinamic Rev. 1.09, 2023-FEB-16
- package: QFN-28 5x5 0.5 mm, exposed pad = GND
- supply pin: 22,28 (VS); 15 (VCC_IO)
- extracted: 2026-09-15

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 22,28 | VS | power_in | in | -0.5 to 32 V | operating 5.5-29 V with the internal regulator; 33 V is the bridge ceiling incl. ringing; 100 nF at each pin + >=100 uF low-ESR bulk | §19 p.75, §20.1 p.75, §3.1 p.11 |
| 15 | VCC_IO | power_in | in | -0.5 to 5.5 V | operating 3.00-5.25 V, 1.50 V min in standby; supplies the digital pins only, not the IC logic; 100 nF | §19 p.75, §20.1 p.75, §2.2 p.10 |
| 8 | 5VOUT | power_out | out | 4.80 to 5.25 V | internal regulator, 25 mA total incl. external load; 2.2-4.7 uF to GND, shortest loop to pad; -0.5 to 5.5 V abs max if fed externally | §20.2 p.77, §19 p.75, §2.2 p.9 |
| 4,5 | CPO,CPI | passive | - | - | charge pump flying cap, 22 nF 50 V between them | §2.2 p.9 |
| 6 | VCP | passive | - | VS to VS+5 V | charge pump reservoir: 100 nF to VS, ~5 V above it, so ~29 V to GND on a 24 V rail; the cap sees only the 5 V difference | §20.2 p.76, §2.2 p.9 |
| 3,18,29 | GND, pad | ground | - | - | pin 29 is the exposed die pad (EP in the filed symbol; the datasheet gives it no number); GND for power drivers + analog, vias into the plane | §2.2 p.10 |
| 21,24 | OA2,OA1 | power_out | out | 0 to VS | coil A; 2.8 A sine peak, 3 A repetitive abs max | §19 p.75, §20.1 p.75, §2.2 p.10 |
| 1,26 | OB2,OB1 | power_out | out | 0 to VS | coil B; 2.8 A sine peak, 3 A repetitive abs max | §19 p.75, §20.1 p.75, §2.2 p.10 |
| 23,27 | BRA,BRB | passive | - | - | sense resistor to GND, or GND direct in RDSon mode; peak sense threshold 325 mV at vsense=0, 180 mV at vsense=1, plus 20 mohm internal BRxy resistance; 0.11 ohm here sits between the table's 100m/1.92 A and 120m/1.64 A rows | §20.2 p.78, §8 p.52, §2.2 p.10 |
| 17 | VREF | analog_in | in | -0.5 to 6 V | 0-2.4 V scales current; left open it self-biases to 1.8 V = 73% current, not 100%; 190-300 kohm to that node; exceeding both VCC_IO and 5VOUT by >10% enables a test mode | §19 p.75, §20.2 p.79, §9 p.53 |
| 2 | ENN | logic_in | in | -0.5 to VCC_IO+0.5 | high = all motor outputs floating; ENN high also clears a latched DIAG error; held active, full IRUN=31 current flows at power-up | §19 p.75, §2.2 p.9, §8 p.52 |
| 16,19 | STEP,DIR | logic_in | in | -0.5 to VCC_IO+0.5 | DIR has an internal pull-down (132-200 kohm); needs >=0.7*VCC_IO high, <=0.3*VCC_IO low | §19 p.75, §20.2 p.79, §2.2 p.10 |
| 9,10 | MS1_AD0,MS2_AD1 | logic_in | in | -0.5 to VCC_IO+0.5 | internal pull-down; microstep select, and UART address 0-3 | §19 p.75, §20.2 p.79, §2.2 p.9 |
| 7 | SPREAD | logic_in | in | -0.5 to VCC_IO+0.5 | pull-down; low = StealthChop, high = SpreadCycle; may float | §19 p.75, §2.2 p.9 |
| 20 | STDBY | logic_in | in | -0.5 to VCC_IO+0.5 | 80-120 kohm pull-down; high disables the internal regulator; may float | §19 p.75, §20.2 p.79, §2.2 p.10 |
| 13 | CLK | logic_in | in | -0.5 to VCC_IO+0.5 | tie to GND for the internal 12 MHz oscillator; external clock 4-16 MHz | §19 p.75, §20.2 p.77, §2.2 p.9 |
| 14 | PDN_UART | logic_io | io | -0.5 to VCC_IO+0.5 | single-wire UART, Schmitt trigger; drives to VCC_IO-0.2 V at -2 mA; 1 k series from MCU TX; low = standstill current reduction | §19 p.75, §4.3 p.20, §20.2 p.79 |
| 11,12 | DIAG,INDEX | logic_out | out | 0 to VCC_IO | push-pull at VCC_IO level: VCC_IO-0.2 V at -2 mA, 0.2 V at 2 mA; +/-10 mA abs max per digital pin; DIAG high on stall or driver error, cleared by ENN high | §20.2 p.79, §19 p.75, §15.4 p.69 |
| 25 | - | nc | - | - | unused; may tie to GND for routing | §2.2 p.10 |
