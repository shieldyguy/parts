* voice.inc -- one voice of the resonant DCO: two OTA integrators in a loop,
* a third OTA for the resonance, and one reset switch on each integrator.
*
*   d(bp)/dt = w*( -(lp-vref) - damp*(bp-vref) )     w = gm*k/C, gm = Iabc/(2*VT)
*   d(lp)/dt = w*(  (bp-vref) )
*
* What comes in from outside the voice:
*   reset     the voice timer's pulse (3.3 V logic). High: both caps on their levels.
*   level     what the lp integrator is reset to (a DAC, through a hold amplifier)
*   level2    what the bp integrator is reset to (a DAC)
*   abc1,abc2 the two integrators' bias currents: the exponential converter's output
*   abc3      the resonance amplifier's bias current: damp is proportional to it
*   vref      the centre the wave swings about (half the DAC reference)
*   vp, vn    LM13700 supplies;  avdd  3.3 V for the switches and followers
* What goes out: lp (the sine) and bp (a quarter turn ahead of it).
.include ../../../parts/LM13700MX_NOPB/spice/model.lib
.include models.lib

* What real parts add that the library's LM13700 model (perfectly matched
* transistors) and nominal values leave out. All zero = nominal. evidence/
* tolerance.py sets them. e_* are fractional errors on the named part.
* An amplifier's offset is put in as a shift of the reference end of the
* resistor on its inverting input, which is the same thing at its pins.
.param vos1=0       ; LM13700 input offset, integrator 1, V (0.4 mV typ, 4 mV max)
.param vos2=0       ; integrator 2
.param vos3=0       ; resonance amplifier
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
.param e_c1=0
.param e_c2=0
.param sw_ron=7.8   ; reset switch on resistance, ohm (7.8 typ, 20 max)
.param sw_qinj=5p   ; its charge injection, C (5 pC typ at 3.3 V)
.param sw_ilk=0     ; its off-state leakage out of the capacitor, A
.param fol_vos1=0   ; follower offsets, V (0.3 mV typ, 1.6 mV max)
.param fol_vos2=0

.subckt VOICE reset level level2 abc1 abc2 abc3 lp bp vref vp vn avdd
+ ra=22k rb=390 rfix=3e6 cint=2.2n
* ---- integrator 1 makes bp. U1A (LM13700 half) into C1, U3A follows.
XO1 abc1 n1p n1m c1 vp vn vn o1b o1d OTA13700D
R1  lp  n1m {ra*(1+e_r1)}
R2  n1m v1r {rb*(1+e_r2)}
Vos1 v1r vref {vos1*(1+rb/ra)}
R3  n1p vref {rb*(1+e_r3)}
R4  bp  n1p {rfix*(1+e_r4)}
C1  c1 0 {cint*(1+e_c1)}
XB1 c1 bp bp avdd 0 TLV9064 vos={fol_vos1}
* ---- integrator 2 makes lp. U1B into C2, U3B follows.
XO2 abc2 n2p n2m c2 vp vn vn o2b o2d OTA13700D
R5  bp  n2p {ra*(1+e_r5)}
R6  n2p vref {rb*(1+e_r6)}
R7  n2m v2r {rb*(1+e_r7)}
Vos2 v2r vref {vos2}
C2  c2 0 {cint*(1+e_c2)}
XB2 c2 lp lp avdd 0 TLV9064 vos={fol_vos2}
* ---- resonance: U2A turns bp into a current in R2, which is damping.
XO3 abc3 n3p n3m n1m vp vn vn o3b o3d OTA13700D
R8  bp  n3p {ra*(1+e_r8)}
R9  n3p vref {rb*(1+e_r9)}
R10 n3m v3r {rb*(1+e_r10)}
Vos3 v3r vref {vos3}
* ---- the resets: S high puts each cap on its level. Y0 is left open.
XS1 c2 s1o level  reset avdd 0 SW3157 ron={sw_ron} qinj={sw_qinj} ilk={sw_ilk}
XS2 c1 s2o level2 reset avdd 0 SW3157 ron={sw_ron} qinj={sw_qinj} ilk={sw_ilk}
* Pins the design leaves open; SPICE wants a path. The diode-bias pins (2, 15)
* float near the input voltage on a real part, so 10 Mohm to vref stands in.
* The buffers are unused: inputs (7, 10) on V-, outputs (8, 9) open.
Ro1b o1b vn 10meg
Ro1d o1d vref 10meg
Ro2b o2b vn 10meg
Ro2d o2d vref 10meg
Ro3b o3b vn 10meg
Ro3d o3d vref 10meg
Rs1o s1o 0 10meg
Rs2o s2o 0 10meg
.ends
