#!/usr/bin/env python3
"""The work in pictures: one figure for each step of WALKTHROUGH.md.

Reads evidence/results/*.json where the result is already there (run
run_all.sh first) and runs a few short simulations for the waveforms. Needs
matplotlib. About three minutes. Writes figures/walk_*.png.
"""
import math, re, sys
import numpy as np
from common import *
import bench, rdco
from req1_sine import nominal_code, Q_ZERO, MISTUNE_F, MISTUNE_Q
from figures import plt, FIG, load, INK, INK2, GREY, BLUE, ORANGE, AQUA, RED, AXIS

LIMIT = dict(color=RED, lw=1.0, ls='--')


def save(fig, name):
    fig.savefig(os.path.join(FIG, name))
    plt.close(fig)
    print('  figures/' + name, flush=True)


def resets(ax, times, **kw):
    for t in times:
        ax.axvline(t, color=GREY, lw=0.8, ls=':', **kw)


# 1 ------------------------------------------------------------------------
def brief_dco():
    """The DCO in the brief, exactly as given."""
    deck = os.path.join(ROOT, 'example', 'dco.cir')
    rdco.run(deck, {}, 'set noaskquit\ntran 1u 10m 0 1u uic\nwrite walk.raw v(ramp) v(reset)\nquit\n')
    raw = os.path.join(ROOT, 'example', 'walk.raw')
    d = rdco.read_raw(raw)
    os.unlink(raw)
    T = 1 / 440.0
    m = (d['time'] > 2 * T) & (d['time'] < 4.4 * T)
    fig, ax = plt.subplots(figsize=(7.5, 2.5))
    ax.plot((d['time'][m] - 2 * T) * 1e3, d['v(ramp)'][m], color=BLUE)
    resets(ax, [k * T * 1e3 for k in range(3)])
    ax.set_xlabel('ms')
    ax.set_ylabel('ramp, V')
    ax.set_title('The brief\'s DCO: one integrator, reset by a timer (dotted) to a level')
    save(fig, 'walk_01_brief_dco.png')


# 2 ------------------------------------------------------------------------
def ideal_wave(ratio=1.0, damp=0.0):
    deck = os.path.join(ROOT, 'ideal', 'rdco.cir')
    T = 1 / 440.0
    step = T / 4000
    rdco.run(deck, dict(fevent=440.0, ratio=ratio, damp=damp, twin=2e-6),
             'set noaskquit\ntran %g %g 0 %g uic\nwrite walk.raw v(lp) v(bp)\nquit\n' % (step, 7.5 * T, step))
    raw = os.path.join(ROOT, 'ideal', 'walk.raw')
    d = rdco.read_raw(raw)
    os.unlink(raw)
    x = rdco.periods(d['time'], d['v(lp)'], 3 * T, T, 4, 2048)
    return d, rdco.thd(x, 4) * 100


def ideal_pair():
    """Two integrators, idealized like the brief's example: tuned, and wrong
    in each of the two ways it can be wrong."""
    T = 1 / 440.0
    fig, ax = plt.subplots(1, 3, figsize=(11, 2.8), sharey=True)
    for a, (ratio, damp, title) in zip(ax, ((1.0, 0.0, 'one turn a period, no loss'),
                                            (0.95, 0.0, 'pair 5 % slow'),
                                            (1.0, 0.05, 'ring losing: 1/Q = 5 %'))):
        d, thd = ideal_wave(ratio, damp)
        m = (d['time'] > 3 * T) & (d['time'] < 5.5 * T)
        t = (d['time'][m] - 3 * T) * 1e3
        a.plot(t, d['v(lp)'][m], color=BLUE, label='lp')
        a.plot(t, d['v(bp)'][m], color=ORANGE, lw=1.2, label='bp')
        resets(a, [k * T * 1e3 for k in range(3)])
        a.set_title('%s: THD %.2f %%' % (title, thd))
        a.set_xlabel('ms')
    ax[0].set_ylabel('V')
    fig.legend(*ax[0].get_legend_handles_labels(), loc='upper right', fontsize=8, ncol=2, bbox_to_anchor=(0.9, 1.08))
    fig.suptitle('The same idea with a state-variable filter\'s two integrators (idealized). Dotted: resets.',
                 fontsize=10, y=1.05, x=0.125, ha='left')
    save(fig, 'walk_02_ideal_pair.png')


# 3 ------------------------------------------------------------------------
def budget():
    """How wrong the analog pair may be before the reset shows."""
    sys.path.insert(0, os.path.join(ROOT, 'ideal'))
    import budget as B
    det = [-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2]
    dq = [-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2]
    win = [0.1, 0.5, 1, 2, 4]
    thd_det = [B.one(ratio=1 + e / 100)[0] for e in det]
    thd_dq = [B.one(damp=e / 100)[0] for e in dq]
    same = [B.one(twin=w / 100 / B.F)[0] for w in win]
    fit = [B.one(twin=w / 100 / B.F, ratio=1 / (1 - w / 100))[0] for w in win]
    fig, ax = plt.subplots(1, 3, figsize=(11, 2.9))
    for a, x, y, xl, title in ((ax[0], det, thd_det, 'pair off the pitch, %', 'Mistuning'),
                               (ax[1], dq, thd_dq, '1/Q left in the ring, %', 'Loss')):
        a.plot(x, y, 'o-', color=BLUE, ms=4)
        a.axhline(1.0, **LIMIT)
        a.text(0, 1.04, 'requirement: 1 %', fontsize=8, color=INK2, va='bottom', ha='center')
        a.set_xlabel(xl)
        a.set_title(title)
        a.set_ylim(0, 2.1)
    ax[0].set_ylabel('THD of the synced sine, %')
    ax[2].plot(win, same, 'o-', color=BLUE, ms=4, label='resonant frequency = pitch')
    ax[2].plot(win, fit, 'o-', color=ORANGE, ms=4, label='raised so a whole turn fits')
    ax[2].axhline(1.0, **LIMIT)
    ax[2].set_xlabel('reset pulse, % of the period')
    ax[2].set_title('The reset pulse itself')
    ax[2].legend(fontsize=8, loc='upper left')
    ax[2].set_ylim(0, max(fit) * 1.1)
    save(fig, 'walk_03_budget.png')
    return dict(det=det, thd_det=thd_det, dq=dq, thd_dq=thd_dq, win=win, same=same, fit=fit)


# 5 ------------------------------------------------------------------------
def reset_closeup():
    """One reset in the hardest case: the top note with the pair ringing at
    3.3 times the pitch, so the reset finds both capacitors far from home."""
    note = 127
    period, pulse = bench.note_timer(note)
    cf, cq = nominal_code(3.3 * rdco.midi_hz(note)), Q_ZERO - 160
    d = bench.run(period, pulse, cf, cq, bench.LEVEL_CODE, ncyc=8)
    t, T, w = d['time'], d['_T'], d['_twin']
    t0 = 6 * T
    m = (t > t0 - 0.4e-6) & (t < t0 + w + 0.9e-6)
    x = (t[m] - t0) * 1e9
    lp = d['v(x1.xv.c2)'][m] - np.interp(t0 + w - 5e-9, t, d['v(x1.level)'])
    home_bp = bench.dac(2048)                      # LEVEL2: the centre
    bp = d['v(x1.xv.c1)'][m] - home_bp
    fig, ax = plt.subplots(1, 2, figsize=(11, 2.9), sharex=True)
    for a, k in zip(ax, (1.0, 1e3)):
        a.axvspan(0, w * 1e9, color=AXIS, alpha=0.35, lw=0)
        a.plot(x, k * lp, color=BLUE, label='lp capacitor')
        a.plot(x, k * bp, color=ORANGE, label='bp capacitor')
        a.set_xlabel('ns from the start of the reset pulse (shaded)')
    ax[0].set_ylabel('V from its reset level')
    ax[0].set_title('Note 127, pair ringing at 3.3 times the pitch')
    ax[0].legend(fontsize=8, loc='upper right')
    ax[1].set_ylim(-12, 12)
    ax[1].set_ylabel('mV from its reset level')
    ax[1].set_title('The same, close up: home in about 120 ns')
    save(fig, 'walk_05_reset.png')


# 6 ------------------------------------------------------------------------
def servo_steps():
    """The firmware's servo closing on the tuning: nominal parts at A4 from a
    deliberately wrong start, and a unit with every part off nominal."""
    import tolerance
    runs = []
    h = bench.lock(69, nominal_code(440.0) + MISTUNE_F, Q_ZERO + MISTUNE_Q, iters=16, verbose=False)
    runs.append(('nominal parts, A4, started 6 % off', BLUE, h))
    rng = np.random.default_rng(1)
    for u in range(4):                                  # unit 4 of evidence/tolerance.py
        p = tolerance.draw(rng)
        p.update(tolerance.converter_spread(rng))
    h = bench.lock(24, nominal_code(rdco.midi_hz(24)), Q_ZERO, iters=24, verbose=False, **p)
    runs.append(('unit 4 of the tolerance run, note 24', ORANGE, h))
    fig, ax = plt.subplots(1, 3, figsize=(11, 2.9), sharex=True)
    for label, color, h in runs:
        i = [r['i'] for r in h]
        ax[0].plot(i, [100 * r['true_detune'] for r in h], 'o-', color=color, ms=4, label=label)
        ax[1].plot(i, [100 * r['true_damp'] for r in h], 'o-', color=color, ms=4)
        ax[2].semilogy(i, [r['thd'] for r in h], 'o-', color=color, ms=4)
    ax[0].set_title('Pair off the pitch, %')
    ax[1].set_title('1/Q left in the ring, %')
    ax[2].set_title('THD, %')
    ax[2].axhline(1.0, **LIMIT)
    ax[2].text(max(len(h) for _, _, h in runs) - 1, 1.1, 'requirement: 1 %', fontsize=8, color=INK2, va='bottom', ha='right')
    ax[2].set_yticks([0.1, 0.2, 0.5, 1, 2, 5])
    ax[2].set_yticklabels(['0.1', '0.2', '0.5', '1', '2', '5'])
    ax[2].minorticks_off()
    for a in ax:
        a.set_xlabel('servo step')
        a.xaxis.get_major_locator().set_params(integer=True)
    ax[0].legend(fontsize=8, loc='upper right')
    save(fig, 'walk_06_servo.png')
    return [(label, [(r['i'], r['code_f'], r['code_q'], r['wide'], r['thd']) for r in h]) for label, _, h in runs]


# 7 ------------------------------------------------------------------------
def controls():
    d = load('req3_control.json')
    if not d:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11, 2.9))
    f = d['freq']
    ax[0].semilogy([r['code'] for r in f], [r['f'] for r in f], 'o-', color=BLUE, ms=4)
    for note, name, x, ha in ((0, 'note 0, 8.18 Hz', 3700, 'right'), (127, 'note 127, 12.5 kHz', 520, 'left')):
        hz = rdco.midi_hz(note)
        ax[0].axhline(hz, color=GREY, lw=0.8, ls=':')
        ax[0].text(x, hz * 1.12, name, fontsize=8, color=INK2, ha=ha)
    ax[0].set_xlabel('frequency DAC code')
    ax[0].set_ylabel('resonant frequency, Hz')
    ax[0].set_title('Frequency: 280 DAC codes an octave (stand-in converter)')
    q = d['res']
    ax[1].plot([r['code'] for r in q], [r['damp'] if 'damp' in r else r.get('invq', 0) for r in q], 'o-', color=BLUE, ms=4)
    ax[1].axhline(0, color=GREY, lw=0.8, ls=':')
    ax[1].text(1100, 0.02, '1/Q = 0: the ring neither dies nor grows', fontsize=8, color=INK2)
    ax[1].set_xlabel('resonance DAC code')
    ax[1].set_ylabel('1/Q')
    ax[1].set_title('Resonance: 1/Q from 0.71 down through zero')
    save(fig, 'walk_07_controls.png')


# 8 ------------------------------------------------------------------------
def eight():
    rows = load('req4_voices.json')
    npz = os.path.join(OUT, 'req4_chord.npz')
    if not rows or not os.path.exists(npz):
        return
    c = np.load(npz)
    fig, ax = plt.subplots(1, 2, figsize=(11, 2.9), gridspec_kw=dict(width_ratios=(1.5, 1)))
    m = (c['t'] > 0.02) & (c['t'] < 0.05)
    ax[0].plot(c['t'][m] * 1e3, c['mo'][m] - np.mean(c['mo'][m]), color=BLUE, lw=1.0)
    ax[0].set_xlabel('ms')
    ax[0].set_ylabel('mixer output, V')
    ax[0].set_title('Eight voices in one simulation: notes %s' % ', '.join(str(r['note']) for r in rows))
    v = [r['voice'] for r in rows]
    ax[1].plot(v, [r['thd_alone'] for r in rows], 'o', color=BLUE, ms=6, label='voice alone')
    ax[1].plot(v, [r['thd'] for r in rows], 's', color=ORANGE, ms=6, label='among the eight')
    ax[1].axhline(1.0, **LIMIT)
    ax[1].text(1, 0.93, 'requirement: 1 %', fontsize=8, color=INK2, va='top')
    ax[1].set_ylim(0, 1.1)
    ax[1].set_xticks(v)
    ax[1].set_xlabel('voice')
    ax[1].set_ylabel('THD, %')
    ax[1].set_title('Each voice\'s sine')
    ax[1].legend(fontsize=8, loc='center right')
    save(fig, 'walk_08_eight_voices.png')


# 9 ------------------------------------------------------------------------
def pitch():
    txt = open(os.path.join(ROOT, 'mcu', 'note_table.h')).read()
    rows = [(int(n), float(c)) for n, c in re.findall(r'/\*\s+(\d+)\s+[\d.]+ Hz\s+([-+][\d.]+) cents', txt)]
    if len(rows) != 128:
        print('  note_table.h: expected 128 notes, found %d' % len(rows))
        return
    n, c = zip(*rows)
    xtal = 1200 * math.log2(1 + 45e-6)
    fig, ax = plt.subplots(figsize=(7.5, 2.7))
    ax.axhspan(-xtal, xtal, color=AXIS, alpha=0.4, lw=0)
    ax.vlines(n, 0, c, color=BLUE, lw=1.2)
    ax.text(1, xtal + 0.006, 'shaded: crystal tolerance, temperature and aging, ±%.3f cents' % xtal, fontsize=8, color=INK2, va='bottom')
    ax.set_ylim(-0.16, 0.16)
    ax.set_xlabel('MIDI note')
    ax.set_ylabel('pitch error, cents')
    ax.set_title('Pitch error from whole-number timer periods, all 128 notes. The requirement, ±1 cent, is six times this scale.')
    save(fig, 'walk_09_pitch.png')


# 10 -----------------------------------------------------------------------
def offsets():
    """The LM13700's input offset: where the wave ends up against the rail,
    for the three reset levels tried."""
    tol = load('tolerance.json')
    if not tol:
        return
    rows = tol['offsets']
    levels = [(0.8, 'lp put on TOP of its swing, 0.8 V'), (-0.8, 'lp put on the BOTTOM, 0.8 V'),
              (-0.65, 'lp on the bottom, 0.65 V')]
    fig, ax = plt.subplots(1, 3, figsize=(11, 3.4), sharey=True)
    for a, (level, title) in zip(ax, levels):
        for key, lo, hi, color, dx, label in (('vos1', 'lp_min', 'lp_max', BLUE, -0.17, 'lp, offset on integrator 1'),
                                              ('vos2', 'bp_min', 'bp_max', ORANGE, 0.17, 'bp, offset on integrator 2')):
            first = True
            for r in rows:
                if r['level'] != level or key not in r['params']:
                    continue
                x = 1e3 * r['params'][key]
                bad = not (r['locked'] and r['thd'] < 1.0)
                a.plot([x + dx, x + dx], [r[lo], r[hi]], color=color, lw=5, solid_capstyle='butt',
                       label=label if first else None)
                first = False
                if bad:
                    a.plot(x + dx, 2.55, 'x', color=RED, ms=7, mew=2)
                    a.text(x + dx, 2.68, ('%.2f %%' if r['thd'] < 10 else '%.0f %%') % r['thd'], fontsize=8,
                           ha='center', color=INK)
        a.axhline(0.02, **LIMIT)
        a.set_title(title)
        a.set_xlabel('input offset, mV (datasheet limit ±4)')
        a.set_xticks([-4, -2, -1, 1, 2, 4])
    ax[0].set_ylabel('where the wave swings, V')
    ax[0].set_ylim(-0.1, 2.9)
    fig.legend(*ax[0].get_legend_handles_labels(), loc='upper right', fontsize=8, ncol=2, bbox_to_anchor=(0.9, 1.1))
    fig.suptitle('A4 sine with one LM13700 offset at a time. Dashed: the followers\' lower limit.\nRed cross: THD over 1 %, with the THD.',
                 fontsize=10, y=1.1, x=0.125, ha='left')
    save(fig, 'walk_10_offsets.png')


# 11 -----------------------------------------------------------------------
def leakage():
    rows = load('leakage.json')
    if not rows:
        return
    notes = sorted(set(r['note'] for r in rows))
    leaks = sorted(set(r['ilk'] for r in rows))
    fig, ax = plt.subplots(figsize=(7.5, 2.9))
    for r in rows:
        x, y = leaks.index(r['ilk']), notes.index(r['note'])
        ok = r['locked'] and r['thd'] < 1.0
        ax.plot(x, y, 'o' if ok else 'x', color=BLUE if ok else RED, ms=9, mew=2)
        ax.text(x + 0.14, y, ('%.2f %%' % r['thd']) if ok else 'fails', fontsize=8, va='center', color=INK)
    ax.set_xticks(range(len(leaks)))
    ax.set_xticklabels(['%g nA' % (l * 1e9) for l in leaks])
    ax.set_yticks(range(len(notes)))
    ax.set_yticklabels(['note %d, %.3g Hz' % (n, rdco.midi_hz(n)) for n in notes])
    ax.set_xlim(-0.4, len(leaks) - 0.3)
    ax.set_ylim(-0.6, len(notes) - 0.4)
    ax.grid(False)
    ax.set_xlabel('leakage out of each integrator capacitor (the reset switch\'s sheet limit is 200 nA)')
    ax.set_title('Lowest notes against reset-switch leakage: THD at lock')
    save(fig, 'walk_11_leakage.png')


# 12 -----------------------------------------------------------------------
def units():
    tol = load('tolerance.json')
    if not tol:
        return
    rows = tol['units']
    fig, ax = plt.subplots(figsize=(7.5, 2.7))
    for note, color, mk in zip(sorted(set(r['note'] for r in rows)), (BLUE, ORANGE, AQUA), ('o', 's', '^')):
        rr = [r for r in rows if r['note'] == note]
        ax.plot([int(r['tag'].split()[1]) for r in rr], [r['thd'] for r in rr], mk, color=color, ms=6,
                label='note %d' % note)
    ax.axhline(1.0, **LIMIT)
    ax.text(1, 0.93, 'requirement: 1 %', fontsize=8, color=INK2, va='top')
    ax.set_ylim(0, 1.1)
    ax.set_xticks(range(1, 13))
    ax.set_xlabel('unit (every part drawn from its tolerance; 0 to 50 °C; rails and converter spread)')
    ax.set_ylabel('THD at lock, %')
    ax.set_title('Twelve units with real parts\' tolerances')
    ax.legend(fontsize=8, ncol=3, loc='center right')
    save(fig, 'walk_12_units.png')


def main():
    os.makedirs(FIG, exist_ok=True)
    only = sys.argv[1:]
    steps = [brief_dco, ideal_pair, budget, reset_closeup, servo_steps, controls, eight, pitch, offsets, leakage, units]
    out = {}
    for fn in steps:
        if only and fn.__name__ not in only:
            continue
        out[fn.__name__] = fn()
    print('figures written to figures/')
    return 0


if __name__ == '__main__':
    sys.exit(main())
