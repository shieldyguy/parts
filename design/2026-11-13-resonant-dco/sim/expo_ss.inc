* expo_ss.inc -- Chris's exponential converter: the house block expo-ss-3v3
* (tools/library/blocks/expo-ss-3v3), as its own simulation has it: subcircuit
* EXPOSS, the op amp OPA and the transistor Q3906 copied from
* legs/design/2026-09-19-legs/sim/env500/exposs.lib and exposum.lib.
* The values are the block's (R12 3.9k, R13 422, R14 30k, R7 R8 36.5k), with the
* two knobs its plan names turned for this voice:
*   R1  576k -> 62k   Iref = VREF/R1 = 26.6 uA at CV = VREF: the middle of what
*                     both LM13700 bias pins together need, 0.70 uA to 1.10 mA
*   R11 1k -> 470     the ceiling, so 1.1 mA still fits under the 3.3 V rail
* The law: IOUT = Iref * exp(3.10/V * (CV - VREF)), 4.47 octaves a volt.
.subckt EXPOSS VCC VREF CV POT IOUT CV2 r9=1e12 r1=62k r11=470 r12=3.9k r13=422 r14=30k r7=36.5k r8=36.5k
Q1A RCA VREF EM Q3906
R1 RCA 0 {r1}
C2 RCA OPO 30p
XU1B VREF RCA OPO VCC OPA
R11 OPO EM {r11}
XU1A VREF SN VOUT VCC OPA
R14 SN VOUT {r14}
R7 CV SN {r7}
R8 POT SN {r8}
R9 CV2 SN {r9}
R12 VOUT VB2 {r12}
R13 VB2 VREF {r13}
Q1B IOUT VB2 EM Q3906
.ends
.subckt OPA p n out vcc
B1 0 y I = min(max(2.83e-4*(V(p)-V(n)), -210u), 210u)
C1 y 0 10p
R1 y 0 353Meg
* (clamp diodes held at 27 C, as in models.lib: a numerical knee, not a junction)
D1 y vcc DCL temp=27
D2 0 y DCL temp=27
B2 out 0 V=min(max(V(y), 0.02), V(vcc)-0.03)
.model DCL D(IS=1e-15 N=0.05)
.ends
.model Q3906 PNP(IS=1.41f XTI=3 EG=1.11 VAF=18.7 BF=180.7 NE=1.5 IKF=80m XTB=1.5 BR=4.977 NC=2 RC=2.5 CJC=9.728p MJC=.5776 VJC=.75 FC=.5 CJE=8.063p MJE=.3677 VJE=.75 TR=33.42n TF=179.3p ITF=.4 VTF=4 XTF=6 RB=10)
