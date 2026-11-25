#!/usr/bin/env python3
"""What refreshing the held control voltages leaves behind.

The audio path is never sampled, but the control voltages are held on
capacitors and topped up 25 000 times a second, and that is a clocked thing
that is not the voice's own timer. This measures what it leaves on a hold
capacitor (sim/hold.cir) at the multiplexer's typical and maximum leakage,
and works out the lines that would put beside a note.

It is not aliasing (nothing is folded: the lines sit at 25 kHz and its
multiples, plus and minus the note's harmonics), but it is not a harmonic of
the note either, so it is counted here rather than waved away.
"""
import sys
import numpy as np
from common import *
import rdco

DECK = os.path.join(ROOT, 'sim', 'hold.cir')
FRAME = 40e-6


def ripple(ilk, vme=1.824, vother=0.4, ch=33e-9):
    rdco.run(DECK, dict(ilk=ilk, vme=vme, vother=vother, ch=ch, tstop=3e-3, tstep=0.05e-6))
    raw = os.path.join(ROOT, 'sim', 'hold.raw')
    d = rdco.read_raw(raw)
    os.unlink(raw)
    t, v = d['time'], d['v(out)']
    # the last 16 frames, 400 points a frame
    nfr, m = 16, 400
    t0 = t[-1] - (nfr + 0.5) * FRAME
    t0 = np.ceil(t0 / FRAME) * FRAME
    x = rdco.periods(t, v, t0, FRAME, nfr, m)
    s = rdco.spectrum(x)
    return dict(mean=float(np.mean(x)), err=float(np.mean(x) - vme), pp=float(x.max() - x.min()),
                line25k=float(s[nfr]), line50k=float(s[2 * nfr]))


def main():
    rep = Report('cv_refresh')
    rep('Refresh of a held control voltage: 8 channels, 5 us each, 25 kHz frame, 33 nF C0G')
    rep('leakage             | static error | ripple p-p | 25 kHz line | as AM on a 0.8 V level')
    out = {}
    for name, ilk in (('1 nA (typ, 25 C)', 1e-9), ('25 nA (max, 25 C)', 25e-9),
                      ('800 nA (max, 85 C)', 800e-9)):
        r = ripple(ilk)
        dbc = 20 * np.log10(max(r['line25k'], 1e-15) / 0.8 / 2)   # each AM sideband is half the depth
        out[name] = dict(r, sideband_dbc=dbc)
        rep('%-19s | %+8.1f uV | %8.1f uV | %8.2f uV | sidebands at 25 kHz +- f0: %.0f dBc' % (
            name, 1e6 * r['err'], 1e6 * r['pp'], 1e6 * r['line25k'], dbc))
    rep('')
    rep('The same ripple on the frequency voltage moves the resonant frequency by')
    r = out['25 nA (max, 25 C)']
    rep('  %.5f %% (25 nA case), and in the synced sine that only changes how far the' % (
        100 * np.log(2) * r['pp'] / 0.14))
    rep('  reset has to correct, which is second order: nothing to count.')
    rep('Where the lines land: 25 kHz - f0 is above 20 kHz for every note below 5 kHz.')
    rep('For the top notes it falls in the audio band, e.g. 12 456 Hz beside note 127.')
    typ = out['1 nA (typ, 25 C)']['sideband_dbc']
    mx = out['25 nA (max, 25 C)']['sideband_dbc']
    rep.check(mx < -80, 'refresh line beside the note, 25 C worst-case leakage: %.0f dBc (typical %.0f dBc)' % (mx, typ))
    save('cv_refresh.json', out)
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
