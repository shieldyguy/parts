# node order of .subckt OTA13700D in model.lib -> symbol pin
# (part.json owner 1: ABC 16, + 14, - 13, out 12, buffer 10 -> 9, diode bias 15;
#  owner 2: ABC 1, + 3, - 4, out 5, buffer 7 -> 8, diode bias 2; V+ 11, V- 6)
# The model is legs sim/ota13700d.lib, transistor level. The datasheet rates the
# part from +-2 V (JLC lists 9.5 V single); on 3.3 V the Wilson mirrors' headroom
# around an output held at VREF is the thing to check.
ABC 16
INP 14
INN 13
OUT 12
VP 11
VN 6
BIN 10
BOUT 9
DB 15
unit 2
ABC 1
INP 3
INN 4
OUT 5
VP 11
VN 6
BIN 7
BOUT 8
DB 2
