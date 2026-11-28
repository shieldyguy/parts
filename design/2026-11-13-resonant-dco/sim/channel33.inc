* channel33.inc -- one complete voice on the house 3.3 V core.
*
*   cvf  held control voltage for frequency -> hold amp -> expo-ss-3v3 -> both bias pins
*   cvq  held control voltage for resonance -> hold amp + Q1 -> abc3:  Iq = (vtop - cvq)/R12 (10k)
*   cvl  held control voltage for level     -> hold amp -> R13/C4 -> the lp reservoir
*   level2  the bp reset level, one buffered DAC output shared by the eight voices
.include voice33.inc
.include expo_ss.inc
.model BC856B PNP(IS=2e-14 BF=300 VAF=30 IKF=0.1 RB=10 CJE=10p CJC=5p TF=0.8n)

.param ex_r1=62k    ; the converter's reference resistor: sets its current at CV = VREF
.param ex_r11=470   ; and its scale resistor: volts per octave
.param e_rq=0       ; the resonance source's 10k, fraction off nominal
.subckt CHANNEL33 reset cvf cvq cvl level2 lp bp vref vrs vtop vcc
XHF cvf hf hf vcc 0 TLV9064
XEX vcc vref hf vref abc vref EXPOSS r1={ex_r1} r11={ex_r11}
XHQ cvq qe qo vcc 0 TLV9064
R11 qo qb 10k
C3  qo qe 220p
Q1  abc3 qb qe BC856B
R12 vtop qe {10k*(1+e_rq)}
XHL cvl hl hl vcc 0 TLV9064
R13 hl level 47
C4  level 0 1u
XV reset level level2 abc abc3 lp bp vref vrs vcc VOICE33
Ca1 abc 0 10p
Ca3 abc3 0 10p
.ends
