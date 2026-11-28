#!/usr/bin/env python3
"""The voice on the house 3.3 V core with Chris's exponential converter
(expo-ss-3v3, sim/expo_ss.inc) setting the bias current from a control
voltage. Bench-tuned by the control voltage: not yet the firmware's servo."""
import math, sys
from common import *
import core, rdco

core.VREF = 1.65
DECK = os.path.join(ROOT, 'sim', 'core33e.cir')
K = 3.10          # the converter's law, per volt
IREF = 1.65 / 62e3


def tune(f, iq=1.1e-6, iters=7):
    cv = 1.65 + math.log(2 * f / 23.2e6 / IREF) / K
    for i in range(iters):
        d = core.run(f, 0.0, iq, level=0.8, deck=DECK, cv=cv)
        r = core.measure(d)
        if abs(r['detune']) < 2e-4 and abs(r['damp']) < 2e-4:
            break
        cv -= math.log(1 + r['detune']) / K
        iq = max(iq - r['damp'] / 7408.0, 1e-12)
    return cv, iq, r, i + 1


def main():
    rep = Report('expo_look')
    rep('The 3.3 V voice with the house converter expo-ss-3v3 (R1 62k, R11 470), control voltage tuned on the bench')
    rep('note     f Hz     CV V    DAC code of 4096 | Iq uA | THD %  | steps')
    rows = []
    for note in (0, 24, 48, 69, 96, 120, 127):
        f = rdco.midi_hz(note)
        cv, iq, r, n = tune(f)
        rows.append(dict(note=note, f=f, cv=cv, iq=iq, thd=r['thd'], detune=r['detune'], damp=r['damp']))
        rep('%4d %9.3f  %.4f   %7.1f          | %.3f | %.3f  | %d' % (note, f, cv, cv / 3.3 * 4096, iq * 1e6, r['thd'], n))
    span = (rows[-1]['cv'] - rows[0]['cv'])
    rep('')
    rep('note 0 to note 127 takes %.3f V of the DAC\'s 3.3 V: %.0f codes an octave, one code is %.1f cents' % (
        span, span / 3.3 * 4096 / (127 / 12.0), 1200 * (127 / 12.0) / (span / 3.3 * 4096)))
    rep.check(all(r['thd'] < 1.0 for r in rows), 'synced sine under 1 %% THD at every note tried, the converter making the current (worst %.3f %%)' % max(r['thd'] for r in rows))
    rep.check(0.15 < rows[0]['cv'] and rows[-1]['cv'] < 3.15, 'the whole keyboard sits inside the DAC\'s range with 0.15 V to spare at each end (%.3f to %.3f V)' % (rows[0]['cv'], rows[-1]['cv']))
    save('expo_look.json', rows)
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
