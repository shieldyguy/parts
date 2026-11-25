* voice33.inc -- the voice on the house 3.3 V core (tools/library/blocks/
* svf-lm13700-3v3): one rail, everything about VREF = VCC/2. Each LM13700 half
* drives the summing node of an op amp integrator, so the OTA's output sits at
* VREF and the swing is on the op amp. FIRST LOOK, 11/15: bias currents set
* directly, nominal parts.
*
*   d(bp)/dt = w*( -(lp-vref) - damp*(bp-vref) )     w = gm*k/C, gm = Iabc/(2*VT)
*   d(lp)/dt = w*(  (bp-vref) )
*
* Both integrators invert, so the OTA inputs are swapped against voice.inc.
* The reset: a reservoir capacitor sits charged between the level DAC and VRS
* (the board's RC copy of VREF: its charging current stays off VREF itself).
* For the pulse two switches lay it across the integrator capacitor instead,
* plate for plate: the capacitor takes the reservoir's voltage, the op amp
* stays in closed loop with its summing node at VREF, and in the sine, where
* the capacitor is already at the level, nothing moves at all.
.include ../../../parts/LM13700MX_NOPB/spice/model.lib
.include models.lib
.param sw_ron=7.8
.param sw_qinj=5p
.param sw_ilk=0
.param vos1=0      ; LM13700 input offset, integrator 1, V (0.4 mV typ, 4 mV max)
.param vos2=0      ; integrator 2
.param vos3=0      ; resonance amplifier
.param cres=1u     ; each reset reservoir, F: the level is short by 2.2 nF / cres of the jump (0.22 %)
.param rser=1m     ; in series with each integrator capacitor, ohm (not fitted: 1 m)
.param int_vos1=0  ; integrator op amp offsets, V (TLV9064: 0.3 mV typ, 1.6 mV max)
.param int_vos2=0
.param e_r1=0
.param e_r2=0
.param e_r3=0
.param e_r4=0
.param e_r5=0
.param e_r6=0
.param e_r7=0
.param e_r8=0
.param e_r9=0
.param e_r10=0
.param e_c1=0     ; integrator capacitors, fraction off nominal
.param e_c2=0
.param csn=1p      ; from each summing node to VREF: NOT FITTED (1 pF here). 2.2 nF cut the switches' 280 mV, 50 ns kick to 24 mV
*                    but loads the op amp: a hard reset then rings and stops 30 to 54 mV short. Without it: 1 mV.
.subckt VOICE33 reset levl levl2 abc abc3 lp bp vref vrs vcc
+ ra=22k rb=390 rfix=3e6 cint=2.2n cres={cres} csn={csn}
* ---- integrator 1 makes bp: U1A into the summing node s1, C1 round the op amp
XO1 abc n1p n1m s1 vcc 0 vref o1b o1d OTA13700D
R1  lp  n1p {ra*(1+e_r1)}
R3  n1p vref {rb*(1+e_r3)}
R2  n1m v1r {rb*(1+e_r2)}
Vos1 v1r vref {vos1*(1+rb/rfix)}
R4  bp  n1m {rfix*(1+e_r4)}
C1  s1 c1x {cint*(1+e_c1)}
Rs1 c1x bp {rser}
XI1 vref s1 bp vcc 0 TLV9064 vos={int_vos1}
* ---- integrator 2 makes lp
XO2 abc n2p n2m s2 vcc 0 vref o2b o2d OTA13700D
R5  bp  n2m {ra*(1+e_r5)}
R7  n2m vref {rb*(1+e_r7)}
R6  n2p v2r {rb*(1+e_r6)}
Vos2 v2r vref {vos2}
C2  s2 c2x {cint*(1+e_c2)}
Rs2 c2x lp {rser}
XI2 vref s2 lp vcc 0 TLV9064 vos={int_vos2}
* ---- resonance: U2A turns bp into a current in R3, which is damping
XO3 abc3 n3p n3m n1p vcc 0 vref o3b o3d OTA13700D
R8  bp  n3p {ra*(1+e_r8)}
R9  n3p vref {rb*(1+e_r9)}
R10 n3m v3r {rb*(1+e_r10)}
Vos3 v3r vref {vos3}
* ---- the resets: a flying reservoir on each integrator
XS1 bp levl2 p1 reset vcc 0 SW3157 ron={sw_ron} qinj={sw_qinj} ilk={sw_ilk}
XS2 s1 vrs   q1 reset vcc 0 SW3157 ron={sw_ron} qinj={sw_qinj} ilk={sw_ilk}
CR1 p1 q1 {cres}
XS3 lp levl  p2 reset vcc 0 SW3157 ron={sw_ron} qinj={sw_qinj} ilk={sw_ilk}
XS4 s2 vrs   q2 reset vcc 0 SW3157 ron={sw_ron} qinj={sw_qinj} ilk={sw_ilk}
CR2 p2 q2 {cres}
Cs1 s1 vref {csn}
Cs2 s2 vref {csn}
* the capacitor voltages under the names the grounded-capacitor core had
Ec1 c1 0 bp 0 1
Ec2 c2 0 lp 0 1
* ---- the unused buffers parked as the block has them; diode-bias pins need a DC path
Rb1 o1b vref 1e6
Rb2 o2b vref 1e6
Rb3 o3b vref 1e6
Rdb1 o1d vref 1e7
Rdb2 o2d vref 1e7
Rdb3 o3d vref 1e7
.ends
