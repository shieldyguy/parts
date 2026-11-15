#!/usr/bin/env python3
"""First look at the voice on the house 3.3 V core (sim/voice33.inc): bench-
tuned at three notes, with a picture of A4 and of one reset. Not yet the
firmware's servo and not yet the real exponential converter."""
import sys
import numpy as np
from common import *
import core, rdco
from figures import plt, FIG, INK2, GREY, BLUE, ORANGE, AQUA, AXIS

core.VREF = 1.65
DECK = os.path.join(ROOT, 'sim', 'core33.cir')


def main():
    rep = Report('core33_look')
    rep('The voice on the house 3.3 V core (svf-lm13700-3v3 with a flying-capacitor reset), bias currents set directly')
    rep('note     f Hz     Iabc uA   Iq uA  | THD %  to 20 kHz | lp swing V     bp swing V    | centres mV (lp, bp)')
    keep = None
    for note in (0, 36, 69, 96, 127):
        f = rdco.midi_hz(note)
        ia, iq, r, h = core.tune(f, f / 23.2e6, 1e-6, level=0.8, iters=6, deck=DECK)
        rep('%4d %9.3f  %8.3f  %6.3f  | %.3f   %.3f    | %.3f..%.3f  %.3f..%.3f  | %+.1f %+.1f' % (
            note, f, ia * 1e6, iq * 1e6, r['thd'], r['thd20k'], r['lp_min'], r['lp_max'], r['bp_min'], r['bp_max'],
            1e3 * r['c1'], 1e3 * r['c2']))
        if note == 69:
            keep = (f, ia, iq)
        worst = max(r['thd'], locals().get('worst', 0))
    rep.check(worst < 1.0, 'synced sine under 1 %% THD at every note tried on one 3.3 V rail (worst %.3f %%)' % worst)
    f, ia, iq = keep
    d = core.run(f, ia, iq, level=0.8, deck=DECK, ncyc=8)
    t, T = d['time'], d['_T']
    fig, ax = plt.subplots(1, 2, figsize=(11, 2.9), gridspec_kw=dict(width_ratios=(1.5, 1)))
    m = (t > 5 * T) & (t < 7.5 * T)
    x = (t[m] - 5 * T) * 1e3
    ax[0].plot(x, d['v(lp)'][m], color=BLUE, label='lp')
    ax[0].plot(x, d['v(bp)'][m], color=ORANGE, lw=1.2, label='bp')
    ax[0].plot(x, d['v(x1.s1)'][m], color=AQUA, lw=1.0, label='an integrator\'s summing node')
    for k in range(3):
        ax[0].axvline(k * T * 1e3, color=GREY, lw=0.8, ls=':')
    for y in (0, 3.3):
        ax[0].axhline(y, color=AXIS, lw=1.0)
    ax[0].set_ylim(-0.1, 3.4)
    ax[0].set_xlabel('ms')
    ax[0].set_ylabel('V (the rail is 0 to 3.3)')
    ax[0].set_title('A4 on one 3.3 V rail, about VREF = 1.65 V. Dotted: resets.')
    ax[0].legend(fontsize=8, loc='upper right', ncol=3)
    w = d['_twin']
    t0 = 6 * T
    m = (t > t0 - 0.4e-6) & (t < t0 + w + 0.9e-6)
    x = (t[m] - t0) * 1e9
    ax[1].axvspan(0, w * 1e9, color=AXIS, alpha=0.35, lw=0)
    ax[1].plot(x, 1e3 * (d['v(lp)'][m] - np.interp(t0 - 0.3e-6, t, d['v(lp)'])), color=BLUE, label='lp')
    ax[1].plot(x, 1e3 * (d['v(bp)'][m] - np.interp(t0 - 0.3e-6, t, d['v(bp)'])), color=ORANGE, label='bp')
    ax[1].set_xlabel('ns from the start of the reset pulse (shaded)')
    ax[1].set_ylabel('mV from where it was')
    ax[1].set_title('One reset of the tuned sine')
    ax[1].legend(fontsize=8, loc='upper left')
    fig.savefig(os.path.join(FIG, 'core33_look.png'))
    plt.close(fig)
    rep('figures/core33_look.png')
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
