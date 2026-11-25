#!/usr/bin/env python3
"""Pictures of the evidence, for the README. Needs matplotlib; everything
else in this folder runs without it. Reads evidence/results/*.json where a
result is already there, and runs a few short simulations for the waveforms."""
import json, math, sys
import numpy as np
from common import *
import bench, rdco
from req1_sine import nominal_code, Q_ZERO

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

FIG = os.path.join(ROOT, 'figures')
# one palette for every figure: blue = lp, orange = bp, aqua = a third series,
# red only for limits and failures
INK, INK2, GREY = '#0b0b0b', '#52514e', '#898781'
BLUE, ORANGE, AQUA, RED = '#2a78d6', '#eb6834', '#1baf7a', '#d03b3b'
SURFACE, GRID, AXIS = '#fcfcfb', '#e1e0d9', '#c3c2b7'
plt.rcParams.update({'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.edgecolor': AXIS, 'axes.labelcolor': INK, 'xtick.color': INK, 'ytick.color': INK,
                     'figure.dpi': 150, 'savefig.bbox': 'tight', 'axes.grid': True, 'grid.color': GRID,
                     'grid.linewidth': 0.6, 'figure.facecolor': SURFACE, 'axes.facecolor': SURFACE,
                     'savefig.facecolor': SURFACE, 'text.color': INK, 'axes.titlesize': 10,
                     'axes.titleweight': 'bold', 'axes.titlelocation': 'left', 'legend.frameon': False,
                     'lines.linewidth': 1.6})


def load(name):
    p = os.path.join(OUT, name)
    return json.load(open(p)) if os.path.exists(p) else None


def waveforms():
    """The sine at lock, and the same voice 2 % flat and with 2 % of 1/Q left:
    what the servo is for."""
    h = bench.lock(69, nominal_code(440.0), Q_ZERO, iters=8, verbose=False)
    cf, cq = h[-1]['code_f'], h[-1]['code_q']
    period, pulse = bench.note_timer(69)
    T = period / bench.F_TIM
    fig, ax = plt.subplots(1, 3, figsize=(11, 2.9), sharey=True)
    for a, (dcf, dcq, title) in zip(ax, ((0, 0, 'locked by the servo'), (-8, 0, 'pair 2 % flat'), (0, -66, 'ring losing: 1/Q = 2 %'))):
        d = bench.run(period, pulse, cf + dcf, cq + dcq, bench.LEVEL_CODE, ncyc=9)
        m = (d['time'] > 5 * T) & (d['time'] < 7.5 * T)
        t = (d['time'][m] - 5 * T) * 1e3
        a.plot(t, d['v(lp)'][m], color=BLUE, lw=1.4, label='lp')
        a.plot(t, d['v(bp)'][m], color=ORANGE, lw=1.2, label='bp')
        r = bench.referee(d)
        for k in (1, 2):
            a.axvline(k * T * 1e3, color=GREY, lw=0.8, ls=':')
        a.set_title('%s: THD %.2f %%' % (title, r['thd']), fontsize=10)
        a.set_xlabel('ms')
    ax[0].set_ylabel('V')
    fig.legend(*ax[0].get_legend_handles_labels(), loc='upper right', fontsize=8, ncol=2, bbox_to_anchor=(0.9, 1.07))
    fig.suptitle('A4 from the simulated voice. Dotted: the timer\'s resets.', fontsize=10, y=1.04)
    fig.savefig(os.path.join(FIG, 'sine_lock.png'))
    plt.close(fig)


def resonant():
    """What it is for: the pair ringing above the pitch, reset every period."""
    period, pulse = bench.note_timer(45)
    T = period / bench.F_TIM
    fig, ax = plt.subplots(1, 3, figsize=(11, 2.9), sharey=True)
    for a, (ratio, dq, title) in zip(ax, ((3.0, 100, 'ringing at 3x the pitch, 1/Q 0.03'),
                                           (7.3, 260, 'at 7.3x, 1/Q 0.08'), (7.3, 1200, 'at 7.3x, 1/Q 0.36'))):
        d = bench.run(period, pulse, nominal_code(ratio * rdco.midi_hz(45)), Q_ZERO - dq, 648, ncyc=6)
        m = (d['time'] > 3 * T) & (d['time'] < 5.2 * T)
        a.plot((d['time'][m] - 3 * T) * 1e3, d['v(lp)'][m], color=BLUE, lw=1.2)
        for k in (1, 2):
            a.axvline(k * T * 1e3, color=GREY, lw=0.8, ls=':')
        a.set_title(title, fontsize=10)
        a.set_xlabel('ms')
    ax[0].set_ylabel('lp, V')
    fig.suptitle('A2 (110 Hz) with the pair set above the pitch: the resonant waves.', fontsize=10, y=1.04)
    fig.savefig(os.path.join(FIG, 'resonant.png'))
    plt.close(fig)


def thd_notes():
    rows = load('req1_sine_all.json') or load('req1_sine.json')
    if not rows:
        return
    rows = rows + (load('req1_sine_temperature.json') or [])
    fig, ax = plt.subplots(figsize=(7.5, 2.8))
    for temp, color in zip(sorted(set(r['temp'] for r in rows), key=lambda t: (t != 27, t)), (BLUE, ORANGE, AQUA)):
        rr = sorted([r for r in rows if r['temp'] == temp], key=lambda r: r['note'])
        ax.plot([r['note'] for r in rr], [r['thd'] for r in rr], 'o-', color=color, ms=3, lw=1, label='%.0f °C' % temp)
    ax.axhline(1.0, color=RED, lw=1, ls='--')
    ax.text(1, 1.03, 'requirement: 1 %', color=INK2, fontsize=8, va='bottom')
    ax.set_ylim(0, 1.2)
    ax.legend(fontsize=8, ncol=3, loc='center right')
    ax.set_xlabel('MIDI note')
    ax.set_ylabel('THD at lock, %')
    ax.set_title('Distortion of the synced sine after the servo locks, all harmonics counted', fontsize=10)
    fig.savefig(os.path.join(FIG, 'thd_notes.png'))
    plt.close(fig)


def alias():
    rows = load('req5_alias.json')
    if not rows:
        return
    fig, ax = plt.subplots(figsize=(7.5, 2.6))
    names = ['timer\nsine 12.5 kHz', 'timer\nresonant 2.09 kHz', 'CONTROL\nsine 12.5 kHz', 'CONTROL\nresonant 2.09 kHz']
    vals = [r['worst_dbc'] for r in rows]
    ax.bar(range(4), [v + 160 for v in vals], bottom=-160, color=[BLUE, BLUE, ORANGE, ORANGE], width=0.55)
    for i, v in enumerate(vals):
        ax.text(i, v + 3, '%.0f dB' % v, ha='center', fontsize=9)
    ax.set_xticks(range(4))
    ax.set_xticklabels(names, fontsize=8)
    ax.set_ylim(-160, 0)
    ax.set_axisbelow(True)
    ax.grid(axis='x', visible=False)
    ax.set_ylabel('largest line between\nharmonics, dB re fundamental')
    ax.set_title('Aliasing search: the design (blue) and a phase-accumulator control (orange)', fontsize=10)
    fig.savefig(os.path.join(FIG, 'alias.png'))
    plt.close(fig)


def main():
    os.makedirs(FIG, exist_ok=True)
    waveforms()
    resonant()
    thd_notes()
    alias()
    print('figures written to figures/')
    return 0


if __name__ == '__main__':
    sys.exit(main())
