# NE556DR — TI dual precision timer

- datasheet: datasheet.pdf — TI SLFS023I, revised March 2025
- package: SOIC-14 (D)
- supply pin: 14 (VCC)
- extracted: 2026-09-09

| Pin | Name | Type | Dir | Swing / Limit | Notes | Source |
|-----|------|------|-----|---------------|-------|--------|
| 1 | DISC A | logic_od | out | 0 to VCC; sinks up to 200 mA (op) / 225 mA (abs max) when active; off-state leakage 20 nA typ / 100 nA max | DISCH: open collector, low-Z path to GND when timer output is low, no active pull-up; sink capability not separately specified — inferred from the generic IO rating since Table 4-1 types DISCH as "Output"; only DISCH-specific spec given is off-state leakage (IDISCH) | §4 p.2 (Table 4-1); §5.1 p.3 (IO); §5.5 p.4 (IDISCH) |
| 2 | THR A | analog_in | in | VCC abs max (MIN not specified) | THRES: end-of-timing comparator input, trips at 2/3 VCC (VT typ 10 V at VCC=15V, 3.3 V at VCC=5V); input current IT typ 30 nA / max 250 nA | §5.1 p.3 (VI); §5.5 p.4 (VT, IT) |
| 3 | CNTL A | analog_in | in | VCC abs max (MIN not specified) | CONT: sets comparator threshold; internally biased to 2/3 VCC if left open (VCONT typ 10 V at VCC=15V, 3.3 V at VCC=5V); also the bypass-cap point | §4 p.2; §5.1 p.3 (VI); §5.5 p.4 (VCONT) |
| 4 | RST A | logic_in | in | VCC abs max (MIN not specified) | RESET, active low, overrides TRIG/THRES; VRESET threshold typ 0.7 V; IRESET typ 0.1 mA at VRESET=VCC, typ -0.4 mA at VRESET=0V | §4 p.2; §5.1 p.3 (VI); §5.5 p.4 (VRESET, IRESET) |
| 5 | OUT A | logic_out | out | 0 to VCC; sinks/sources up to 200 mA (op) / 225 mA (abs max) | Push-pull ("active pullup or pulldown" per Features); VOL typ 0.1 V at 5 mA (VCC=5V) rising to 2.5 V max at 200 mA (VCC=15V); VOH typ VCC-1.7 V at 100 mA, typ 12.5 V at 200 mA (VCC=15V) | §4 p.2; §5.1 p.3 (IO); §5.5 p.5 (VOL, VOH) |
| 6 | TRIG A | analog_in | in | VCC abs max (MIN not specified) | Start-of-timing comparator input, trips at 1/3 VCC (VTRIG typ 5 V at VCC=15V, 1.67 V at VCC=5V); ITRIG typ 0.5 uA / max 2 uA at VTRIG=0V | §4 p.2; §5.1 p.3 (VI); §5.5 p.4 (VTRIG, ITRIG) |
| 7 | GND | ground | — | 0 V (reference) | Ground / reference pin, shared by both timers | §4 p.2 (Table 4-1) |
| 8 | TRIG B | analog_in | in | VCC abs max (MIN not specified) | Start-of-timing comparator input, trips at 1/3 VCC (VTRIG typ 5 V at VCC=15V, 1.67 V at VCC=5V); ITRIG typ 0.5 uA / max 2 uA at VTRIG=0V | §4 p.2; §5.1 p.3 (VI); §5.5 p.4 (VTRIG, ITRIG) |
| 9 | OUT B | logic_out | out | 0 to VCC; sinks/sources up to 200 mA (op) / 225 mA (abs max) | Push-pull; VOL typ 0.1 V at 5 mA (VCC=5V) rising to 2.5 V max at 200 mA (VCC=15V); VOH typ VCC-1.7 V at 100 mA, typ 12.5 V at 200 mA (VCC=15V) | §4 p.2; §5.1 p.3 (IO); §5.5 p.5 (VOL, VOH) |
| 10 | RST B | logic_in | in | VCC abs max (MIN not specified) | RESET, active low, overrides TRIG/THRES; VRESET threshold typ 0.7 V; IRESET typ 0.1 mA at VRESET=VCC, typ -0.4 mA at VRESET=0V | §4 p.2; §5.1 p.3 (VI); §5.5 p.4 (VRESET, IRESET) |
| 11 | CNTL B | analog_in | in | VCC abs max (MIN not specified) | CONT: sets comparator threshold; internally biased to 2/3 VCC if left open (VCONT typ 10 V at VCC=15V, 3.3 V at VCC=5V); also the bypass-cap point | §4 p.2; §5.1 p.3 (VI); §5.5 p.4 (VCONT) |
| 12 | THR B | analog_in | in | VCC abs max (MIN not specified) | THRES: end-of-timing comparator input, trips at 2/3 VCC (VT typ 10 V at VCC=15V, 3.3 V at VCC=5V); input current IT typ 30 nA / max 250 nA | §5.1 p.3 (VI); §5.5 p.4 (VT, IT) |
| 13 | DISC B | logic_od | out | 0 to VCC; sinks up to 200 mA (op) / 225 mA (abs max) when active; off-state leakage 20 nA typ / 100 nA max | DISCH: open collector, low-Z path to GND when timer output is low, no active pull-up; sink capability not separately specified — inferred from the generic IO rating since Table 4-1 types DISCH as "Output"; only DISCH-specific spec given is off-state leakage (IDISCH) | §4 p.2 (Table 4-1); §5.1 p.3 (IO); §5.5 p.4 (IDISCH) |
| 14 | VCC | power_in | in | 18 V abs max; 4.5 to 16 V operating | Supply pin; ICC typ 20 mA (output low, no load, VCC=15V) down to 6 mA (VCC=5V) | §5.1 p.3 (VCC abs max); §5.3 p.3 (VCC operating); §5.5 p.6 (ICC) |
