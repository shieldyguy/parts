#!/usr/bin/env python3
"""Requirement 5: zero aliasing.

Why there is none, by construction:
  * The sound is never sampled. The microcontroller makes no audio; it sets
    DC levels and one reset pulse per period.
  * The reset comes from a timer whose period is a whole number of ticks
    (mcu/notes.py), so every period is the same length. A wave that repeats
    exactly has harmonics of its pitch and nothing else, however sharp its
    edges and however high they reach. Nothing is dithered, nothing is a
    phase accumulator.

What this script does about it:
  A. Simulates the voice at the notes where a sampled oscillator aliases
     worst, over 32 periods, and searches the spectrum between the harmonics.
     Two cases: the top note as a sine, and a resonant setting (the pair
     ringing at about 3.3 times the pitch and reset every period, a wave with
     strong harmonics far past 100 kHz).
  B. A control, so that "found nothing" means something: the same circuit and
     the same settings, but the resets taken from a phase accumulator on a
     1 MHz clock, the way a sampled oscillator would time them. The mean pitch
     is the same; the periods are not all equal. The lines that appear are
     aliases, and the same search finds them.

The search can only see down to the simulator's own noise, which is what
part A reports as its floor. Zero cannot be shown by measuring; the argument
above is the proof and the measurement is the check that nothing was missed.
"""
import math, sys
import numpy as np
from common import *
import bench, rdco
from req1_sine import nominal_code, Q_ZERO

NPER = 32          # periods analysed
SKIP = 8           # periods let go by first
M = 1024           # points per period


def analyse(d, t_start, t_len, out='v(lp)'):
    """Largest line that is not a harmonic of the reset rate, relative to the
    fundamental, in dB; its frequency; and the level of everything
    inharmonic taken together."""
    tt = t_start + np.arange(NPER * M) * (t_len / (NPER * M))
    x = np.interp(tt, d['time'], d[out])
    s = rdco.spectrum(x)
    k = np.arange(len(s))
    off = (k % NPER != 0) & (k > 0) & (k < len(s) - 1)
    f1 = s[NPER]
    i = k[off][np.argmax(s[off])]
    band = off & (k * (1.0 / t_len) < 20e3)          # the part of it under 20 kHz
    return dict(worst_dbc=float(20 * np.log10(s[i] / f1)), worst_hz=float(i / t_len),
                total_dbc=float(20 * np.log10(np.sqrt(np.sum(s[off] ** 2)) / f1)),
                inband_dbc=float(20 * np.log10(max(s[band].max(), 1e-30) / f1)) if band.any() else None,
                inband_hz=float(k[band][np.argmax(s[band])] / t_len) if band.any() else None,
                h2_dbc=float(20 * np.log10(max(s[2 * NPER], 1e-30) / f1)),
                h10_dbc=float(20 * np.log10(max(s[10 * NPER], 1e-30) / f1)))


def job(a):
    name, note, cf, cq, mode = a
    period, pulse = bench.note_timer(note)
    T = period / bench.F_TIM
    n = SKIP + NPER + 1
    if mode == 'timer':
        d = bench.run(period, pulse, cf, cq, bench.LEVEL_CODE, ncyc=n, ppc=6000)
        r = analyse(d, SKIP * T, NPER * T)
        r['periods'] = 'all %d ticks of 170 MHz' % period
    else:
        # A phase accumulator on a 1 MHz clock: reset k falls on the first
        # clock edge at or after k times the wanted period. The wanted period
        # is rounded to a quarter of a clock so the pattern repeats in four.
        clk = 1e-6
        want = round(T / clk * 4) / 4.0
        times = [math.ceil(k * want - 1e-9) * clk for k in range(n + 1)]
        d = bench.run(period, pulse, cf, cq, bench.LEVEL_CODE, ncyc=n, ppc=6000, resets=times,
                      tstop=times[n] - 0.2 * T)
        r = analyse(d, times[SKIP], times[SKIP + NPER] - times[SKIP])
        gaps = sorted(set(int(round((b - a) / clk)) for a, b in zip(times, times[1:])))
        r['periods'] = 'a mix of %s us, mean %.2f us' % (' and '.join(str(g) for g in gaps), want)
    r.update(name=name, note=note, mode=mode, stalls=rdco.STALLS)
    return r


def main():
    rep = Report('req5_alias')
    rep('Requirement 5: zero aliasing')
    # settings: the top note as a sine (codes from the servo), and note 96 ringing at 3.3x
    h = bench.lock(127, nominal_code(rdco.midi_hz(127)), Q_ZERO, iters=8, verbose=False)
    sine = (h[-1]['code_f'], h[-1]['code_q'])
    res = (nominal_code(3.3 * rdco.midi_hz(96)), Q_ZERO - 160)
    jobs = [('note 127 sine, 12.5 kHz', 127, sine[0], sine[1], 'timer'),
            ('note 96 resonant, 2.09 kHz ringing at 6.9 kHz', 96, res[0], res[1], 'timer'),
            ('note 127 sine, 12.5 kHz', 127, sine[0], sine[1], 'accumulator'),
            ('note 96 resonant, 2.09 kHz ringing at 6.9 kHz', 96, res[0], res[1], 'accumulator')]
    rows = pmap(job, jobs)
    rep('%d periods analysed, %d points each. Levels are relative to the fundamental.' % (NPER, M))
    for r in rows:
        rep('')
        rep('%s  -- resets from %s' % (r['name'], 'the voice timer' if r['mode'] == 'timer'
                                        else 'a 1 MHz phase accumulator (CONTROL)'))
        rep('    periods: %s' % r['periods'])
        rep('    harmonics, for scale: 2nd %.0f dB, 10th %.0f dB' % (r['h2_dbc'], r['h10_dbc']))
        rep('    largest line between harmonics: %.0f dB at %.0f Hz' % (r['worst_dbc'], r['worst_hz']))
        if r['inband_dbc'] is not None:
            rep('    largest below 20 kHz:            %.0f dB at %.0f Hz' % (r['inband_dbc'], r['inband_hz']))
        rep('    everything between harmonics:    %.0f dB' % r['total_dbc'])
    t = [r for r in rows if r['mode'] == 'timer']
    c = [r for r in rows if r['mode'] != 'timer']
    rep('')
    floor = max(r['worst_dbc'] for r in t)
    rep.check(floor < -90, 'with the timer, nothing between the harmonics above %.0f dB: the simulator\'s floor' % floor)
    rep.check(min(r['worst_dbc'] for r in c) > floor + 30,
              'the control\'s aliases stand %.0f dB and %.0f dB above that floor, so the search does see aliasing' % (
                  c[0]['worst_dbc'] - floor, c[1]['worst_dbc'] - floor))
    rep('ngspice runs that stalled and were retried: %d' % sum(r['stalls'] for r in rows))
    save('req5_alias.json', rows)
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
