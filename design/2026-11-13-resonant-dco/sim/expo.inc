* expo_standin.inc -- NOT the exponential converter. A stand-in with the same
* socket, so the rest of the design could be built before Chris's converter
* arrived: an ideal current that doubles for every `vpo` volts on cv, and no
* temperature behaviour at all. Nothing handed back is to rest on this file.
*   cv    control voltage in (from the FREQ hold amplifier)
*   abc1, abc2   current out, into the two integrators' bias pins
.param ex_i0=0.35u     ; current at cv0
.param ex_vpo=0.14     ; volts per octave
.subckt EXPO cv abc1 abc2 vp vn cv0=0.25
B1 vp abc1 I = {ex_i0}*exp((v(cv)-{cv0})*{log(2)/ex_vpo})
B2 vp abc2 I = {ex_i0}*exp((v(cv)-{cv0})*{log(2)/ex_vpo})
.ends
