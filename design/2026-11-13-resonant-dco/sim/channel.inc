* channel.inc -- one complete voice: the core (voice.inc) and what sets it.
*
*   cvf  held control voltage for frequency  -> hold amp -> exponential converter -> abc1, abc2
*   cvq  held control voltage for resonance  -> hold amp + Q1 -> abc3:  Iq = (vtop - cvq)/R12
*   cvl  held control voltage for level      -> hold amp -> R13/C4 -> the lp reset switch
*   level2  the bp reset level, one buffered DAC output shared by the eight voices
* The exponential converter is whatever subcircuit EXPO the including deck has
* loaded (sim/expo.inc); it is not part of this design.
.include voice.inc

* BC856B: no model in the library. Generic PNP, gain from the sheet's B group
* (hFE 220..475 at 2 mA), fT >= 100 MHz.
.model BC856B PNP(IS=2e-14 BF=300 VAF=30 IKF=0.1 RB=10 CJE=10p CJC=5p TF=0.8n)

.subckt CHANNEL reset cvf cvq cvl level2 lp bp vref vtop vp vn avdd
* frequency: U4A holds, the converter turns volts into the two bias currents
XHF cvf hf hf avdd 0 TLV9064
XEX hf abc1 abc2 vp vn EXPO
* resonance: U4B holds and, with Q1 and R12, makes Iq = (vtop - cvq)/R12
XHQ cvq qe qo avdd 0 TLV9064
R11 qo qb 10k
C3  qo qe 220p
Q1  abc3 qb qe BC856B
R12 vtop qe 12k
* level: U4C holds, R13 and C4 give the switch a stiff source
XHL cvl hl hl avdd 0 TLV9064
R13 hl level 47
C4  level 0 1u
XV reset level level2 abc1 abc2 abc3 lp bp vref vp vn avdd VOICE
* the bias pins' tracks: a few picofarads each
Ca1 abc1 0 10p
Ca2 abc2 0 10p
Ca3 abc3 0 10p
.ends
