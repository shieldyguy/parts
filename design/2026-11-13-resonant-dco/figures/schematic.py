#!/usr/bin/env python3
"""Draws figures/voice.svg: one voice, as in sim/voice.inc and sim/channel.inc.
The netlists are the circuit; this is a picture of them for reading."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, ACC, MCU = '#1b1f24', '#6a737d', '#b4441f', '#1f5fa8'
out = []


def line(pts, color=INK, w=1.6, dash=None):
    d = ' '.join('%s%g,%g' % ('M' if i == 0 else 'L', x, y) for i, (x, y) in enumerate(pts))
    out.append('<path d="%s" fill="none" stroke="%s" stroke-width="%g"%s stroke-linejoin="round" stroke-linecap="round"/>' % (
        d, color, w, ' stroke-dasharray="%s"' % dash if dash else ''))


def dot(x, y, color=INK):
    out.append('<circle cx="%g" cy="%g" r="3.2" fill="%s"/>' % (x, y, color))


def text(x, y, s, size=12, color=INK, anchor='start', weight='normal', italic=False):
    out.append('<text x="%g" y="%g" font-size="%g" fill="%s" text-anchor="%s" font-weight="%s"%s>%s</text>' % (
        x, y, size, color, anchor, weight, ' font-style="italic"' if italic else '', s))


def res_h(xc, y, name, val, above=True):
    out.append('<rect x="%g" y="%g" width="36" height="12" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (xc - 18, y - 6, INK))
    ty = y - 11 if above else y + 22
    text(xc, ty, '%s %s' % (name, val), 11, anchor='middle')


def res_v(x, yc, name, val, side='r'):
    out.append('<rect x="%g" y="%g" width="12" height="36" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (x - 6, yc - 18, INK))
    if side == 'r':
        text(x + 11, yc - 2, name, 11)
        text(x + 11, yc + 11, val, 11)
    else:
        text(x - 11, yc - 2, name, 11, anchor='end')
        text(x - 11, yc + 11, val, 11, anchor='end')


def cap_v(x, y1, y2, name, val, side='l'):
    ym = (y1 + y2) / 2
    line([(x, y1), (x, ym - 4)])
    line([(x, ym + 4), (x, y2)])
    line([(x - 11, ym - 4), (x + 11, ym - 4)], w=2)
    line([(x - 11, ym + 4), (x + 11, ym + 4)], w=2)
    if side == 'l':
        text(x - 16, ym - 2, name, 11, anchor='end')
        text(x - 16, ym + 11, val, 11, anchor='end')
    else:
        text(x + 16, ym - 2, name, 11)
        text(x + 16, ym + 11, val, 11)


def gnd(x, y):
    line([(x - 10, y), (x + 10, y)], w=2)
    line([(x - 6, y + 4), (x + 6, y + 4)], w=1.6)
    line([(x - 2, y + 8), (x + 2, y + 8)], w=1.6)


def tag(x, y, s, color=SOFT, anchor='middle', dy=0):
    """A named net the wire ends on."""
    out.append('<circle cx="%g" cy="%g" r="3" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (x, y, color))
    ax = x + (9 if anchor == 'start' else -9 if anchor == 'end' else 0)
    text(ax, y + (4 if anchor != 'middle' else 16) + dy, s, 11, color, anchor, 'bold')


def amp(x, y, name, kind, flip=False):
    """Triangle, flat side at x, 56 wide, 56 high, centred on y. flip: points left."""
    s = -1 if flip else 1
    line([(x, y - 28), (x, y + 28), (x + s * 56, y), (x, y - 28)], w=1.8)
    text(x + s * 20, y + 4, kind, 11, SOFT, 'middle', italic=True)
    text(x + s * 30, y - 24, name, 11, anchor='middle', weight='bold')


def pm(x, y, sign, flip=False):
    text(x + (-7 if flip else 7), y + 4, sign, 12, anchor='middle')


def switch(x, y1, y2, name):
    line([(x, y1), (x, y1 + 8)])
    line([(x, y2 - 8), (x, y2)])
    out.append('<circle cx="%g" cy="%g" r="2.6" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (x, y1 + 10, INK))
    out.append('<circle cx="%g" cy="%g" r="2.6" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (x, y2 - 10, INK))
    line([(x, y2 - 12), (x + 11, y1 + 12)], w=1.8)
    text(x - 9, (y1 + y2) / 2 + 4, name, 11, anchor='end', weight='bold')


def box(x, y, w, h, color=INK, fill='#fff', dash=None):
    out.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s" stroke="%s" stroke-width="1.6"%s/>' % (
        x, y, w, h, fill, color, ' stroke-dasharray="%s"' % dash if dash else ''))


W, H = 1240, 760
Y = 340                      # the integrator row

# ------------------------------------------------------------------ title
text(30, 30, 'One voice of the resonant DCO', 17, weight='bold')
text(30, 50, 'sim/voice.inc and sim/channel.inc. Eight of these share the references, LEVEL2, the supplies and the mixer (sim/system.cir).', 12, SOFT)

# ------------------------------------------------- integrator 1 (makes bp)
amp(400, Y, 'U1A', 'gm')
pm(400, Y - 14, '−'); pm(400, Y + 14, '+')
line([(456, Y), (560, Y)])
dot(500, Y); dot(530, Y)
cap_v(500, Y, Y + 58, 'C1', '2.2n C0G')
gnd(500, Y + 58)
amp(560, Y, 'U3A', '×1')
line([(616, Y), (650, Y)])
dot(650, Y)
text(658, Y + 20, 'bp', 13, ACC, weight='bold')

# ------------------------------------------------- integrator 2 (makes lp)
amp(800, Y, 'U1B', 'gm')
pm(800, Y - 14, '+'); pm(800, Y + 14, '−')
line([(856, Y), (960, Y)])
dot(900, Y); dot(930, Y)
cap_v(900, Y, Y + 58, 'C2', '2.2n C0G')
gnd(900, Y + 58)
amp(960, Y, 'U3B', '×1')
line([(1016, Y), (1110, Y)])
dot(1050, Y)
text(1058, Y - 8, 'lp', 13, ACC, weight='bold')
text(1116, Y - 2, 'out: to the mixer (47k),', 11, SOFT)
text(1116, Y + 12, 'and lp, bp to the MCU', 11, SOFT)
text(1116, Y + 26, 'comparators', 11, SOFT)

# bp into integrator 2
line([(650, Y), (650, Y - 14), (712, Y - 14)])
res_h(730, Y - 14, 'R5', '22k')
line([(748, Y - 14), (800, Y - 14)])
dot(772, Y - 14)
line([(772, Y - 14), (772, Y + 50)])
res_v(772, Y + 34, 'R6', '390', 'l')
line([(772, Y + 52), (772, Y + 66)])
line([(800, Y + 14), (790, Y + 14), (790, Y + 66)])
res_v(790, Y + 44, 'R7', '390', 'r')
line([(772, Y + 66), (790, Y + 66)])
tag(781, Y + 66, 'VREF')

# lp back into integrator 1
line([(1050, Y), (1050, 240), (270, 240), (270, Y - 14), (292, Y - 14)])
res_h(310, Y - 14, 'R1', '22k')
line([(328, Y - 14), (400, Y - 14)])
dot(350, Y - 14); dot(384, Y - 14)
line([(384, Y - 14), (384, Y - 70)])
res_v(384, Y - 46, 'R2', '390', 'r')
tag(384, Y - 70, 'VREF', dy=-22)
# + input of integrator 1
line([(400, Y + 14), (384, Y + 14)])
dot(384, Y + 14)
line([(384, Y + 14), (384, Y + 74)])
res_v(384, Y + 46, 'R3', '390', 'r')
tag(384, Y + 74, 'VREF')
# R4: a little of bp back in phase, to cancel the integrators' own loss
line([(650, Y), (650, Y + 110), (578, Y + 110)])
res_h(560, Y + 110, 'R4', '3M', above=False)
line([(542, Y + 110), (340, Y + 110), (340, Y + 14), (384, Y + 14)])

# ------------------------------------------------------------- resonance
RY = 150
amp(540, RY, 'U2A', 'gm', flip=True)
pm(540, RY - 14, '+', True); pm(540, RY + 14, '−', True)
line([(650, Y - 14), (650, RY - 14), (632, RY - 14)])
dot(650, Y - 14)
res_h(614, RY - 14, 'R8', '22k', above=False)
line([(596, RY - 14), (540, RY - 14)])
dot(560, RY - 14)
line([(560, RY - 14), (560, RY - 66)])
res_v(560, RY - 42, 'R9', '390', 'l')
tag(560, RY - 66, 'VREF', dy=-22)
line([(540, RY + 14), (552, RY + 14), (552, RY + 28)])
res_v(552, RY + 46, 'R10', '390', 'r')
tag(552, RY + 66, 'VREF', anchor='end')
line([(484, RY), (350, RY), (350, Y - 14)])
text(356, RY - 8, 'damping: a current in R2', 11, SOFT)
# its bias current
line([(512, RY - 14), (512, 92), (330, 92)])
text(418, 86, 'Iq = (1.80 V − CVQ) / R12', 11, SOFT, 'middle')
# Q1, hold amp U4B, R12
box(236, 66, 94, 52, SOFT, '#fafbfc')
text(283, 88, 'U4B + Q1', 11, anchor='middle', weight='bold')
text(283, 104, 'BC856B, R12 12k', 10.5, SOFT, 'middle')
line([(120, 92), (236, 92)], MCU)
tag(120, 92, 'CVQ', MCU, 'end')
text(40, 70, 'resonance DAC, held', 11, MCU)

# ------------------------------------------------- frequency: the converter
EY = 610
line([(120, EY), (160, EY)], MCU)
tag(120, EY, 'CVF', MCU, 'end')
text(40, EY - 42, 'frequency DAC, held', 11, MCU)
amp(160, EY, 'U4A', '×1')
line([(216, EY), (250, EY)])
box(250, EY - 36, 140, 72, ACC, '#fff7f3', '6 4')
text(320, EY - 8, 'exponential', 12, ACC, 'middle', 'bold')
text(320, EY + 8, 'converter', 12, ACC, 'middle', 'bold')
text(320, EY + 26, "Chris's: sim/expo.inc", 10.5, ACC, 'middle')
line([(390, EY - 16), (428, EY - 16), (428, Y + 14)], ACC)
line([(390, EY + 16), (828, EY + 16), (828, Y + 14)], ACC)
text(434, 508, 'Iabc', 11, ACC)
text(834, 508, 'Iabc', 11, ACC)

# ------------------------------------------------------------- the resets
# S2 on C1 to LEVEL2, S1 on C2 to LEVEL
switch(530, Y, Y + 44, 'S2')
tag(530, Y + 44, 'LEVEL2', MCU, anchor='start', dy=14)
switch(930, Y, Y + 44, 'S1')
line([(930, Y + 44), (930, 540)])
dot(930, 540)
cap_v(930, 540, 596, 'C4', '1u', 'l')
gnd(930, 596)
line([(930, 540), (952, 540)])
res_h(970, 540, 'R13', '47', above=False)
line([(988, 540), (1010, 540)])
amp(1066, 540, 'U4C', '×1', flip=True)
line([(1066, 540), (1100, 540)], MCU)
tag(1100, 540, 'CVL', MCU, 'start')
text(1100, 566, 'level DAC, held', 11, MCU)
# reset line
RYL = 478
line([(120, RYL), (908, RYL)], MCU, 1.6, '5 4')
tag(120, RYL, 'RESET', MCU, 'end')
text(40, RYL - 16, "the voice's timer", 11, MCU)
line([(552, RYL), (552, Y + 22), (540, Y + 22)], MCU, 1.4, '5 4')
line([(908, RYL), (908, Y + 78), (952, Y + 78), (952, Y + 22), (940, Y + 22)], MCU, 1.4, '5 4')
text(962, Y + 82, 'S1, S2: 74LVC1G3157', 11, SOFT)

# ---------------------------------------------------------------- legend
ly = 690
box(30, ly - 22, 1180, 78, '#d0d7de', '#fafbfc')
text(44, ly - 2, 'd(bp)/dt = w·( −lp − (1/Q)·bp ),   d(lp)/dt = w·bp,   w = gm·k/C,   gm = Iabc/(2·VT),   k = R2/(R1+R2).   Signals swing about VREF = 1.024 V.', 12)
text(44, ly + 18, 'U1, U2: LM13700 (on V+ ≈ +6.05 V, V− ≈ −5.5 V).   U3, U4: TLV9064 on 3.3 V.   CVF, CVQ, CVL each come from a DAC through a TMUX1308 channel onto a 33 nF hold capacitor.', 12, SOFT)
text(44, ly + 38, 'RESET high closes S1 and S2 for 1 µs: lp is put on LEVEL (CVL, up to 0.8 V under VREF), bp on LEVEL2 (one buffered DAC for all voices, at VREF). Blue: from the MCU. Orange: not designed here.', 12, SOFT)

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
       'font-family="Helvetica, Arial, sans-serif">\n<rect width="%d" height="%d" fill="#ffffff"/>\n%s\n</svg>\n'
       % (W, H, W, H, W, H, '\n'.join(out)))
with open(os.path.join(HERE, 'voice.svg'), 'w') as f:
    f.write(svg)
print('wrote figures/voice.svg')
