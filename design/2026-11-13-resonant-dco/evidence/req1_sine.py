#!/usr/bin/env python3
"""Requirement 1: synced to the timer, an analog sine at the commanded
frequency, distortion under 1 % counting what the sync adds.

For each note the voice (sim/bench.cir: LM13700 core, exponential converter,
resonance source, level buffer, reset switches, comparators) is started with
its frequency and resonance DAC codes deliberately wrong. The firmware's servo
(mcu/servo.c, the same C that goes on the STM32) is then closed around it,
seeing only the four-plus-four comparator timestamps the capture timer would
hold. When it reports lock, the output's distortion is measured from the
analog waveform over whole periods of the timer.

THD here is every harmonic from the 2nd to the 1023rd over the fundamental,
with no bandwidth limit, so it counts the reset's own glitch. The 20 kHz
column is what an audio analyser set to 20 kHz would read.

    python3 evidence/req1_sine.py                 13 notes across the keyboard, 27 C
    python3 evidence/req1_sine.py --all           all 128 notes
    python3 evidence/req1_sine.py --temps 0,50    other temperatures
    python3 evidence/req1_sine.py --levels 0.8    other reset levels (V from the centre; the
                                                  default is -0.8: lp put on the bottom of its swing)
"""
import argparse, math, sys
from common import *
import bench, rdco

MISTUNE_F = 24        # codes the frequency DAC starts off by (about +6 %)
MISTUNE_Q = -30 if bench.CORE33 else -60      # codes the resonance DAC starts off by (about 1/Q +1.8 %)
Q_ZERO = 3586 if bench.CORE33 else 3585      # where the resonance DAC sits at lock, nominal parts, 27 C


def nominal_code(f):
    """Frequency DAC code the firmware would start from: the converter's law
    on paper. (For the stand-in: 0.35 uA at 0.25 V, doubling every 0.14 V,
    23.2 MHz per amp.)"""
    if bench.CORE33:
        # expo-ss-3v3 with R1 62k: 26.6 uA at VREF, e^3.10 a volt, into both bias pins
        cv = 1.65 + math.log(2 * f / 23.2e6 / (1.65 / 62e3)) / 3.10
    else:
        cv = 0.25 + 0.14 * math.log2(f / (23.2e6 * 0.35e-6))
    return int(round(cv / bench.VREFP * 4096))


def job(a):
    note, temp, level = a
    f = rdco.midi_hz(note)
    code_l = int(round((bench.VREF + level) / bench.VREFP * 4096))
    h = bench.lock(note, nominal_code(f) + MISTUNE_F, Q_ZERO + MISTUNE_Q, code_l=code_l,
                   iters=16, verbose=False, tc=temp)
    first, last = h[0], h[-1]
    return dict(note=note, f=f, temp=temp, level=level, steps=len(h), locked=bool(last['locked']),
                thd0=first['thd'], thd=last['thd'], thd20k=last['thd20k'],
                code_f=last['code_f'], code_q=last['code_q'],
                detune=last['true_detune'], damp=last['true_damp'], fund=float(last['fund']))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--notes', default='0,12,24,36,48,60,69,72,84,96,108,120,127')
    ap.add_argument('--temps', default='27')
    ap.add_argument('--levels', default='0.8' if bench.CORE33 else '-0.8')
    ap.add_argument('--name', default='req1_sine')
    a = ap.parse_args()
    notes = list(range(128)) if a.all else [int(x) for x in a.notes.split(',')]
    temps = [float(x) for x in a.temps.split(',')]
    levels = [float(x) for x in a.levels.split(',')]
    rep = Report(a.name)
    rep('Requirement 1: sine at the commanded frequency, THD < 1 % with the sync counted')
    rep('start: frequency code %+d from nominal, resonance code %+d' % (MISTUNE_F, MISTUNE_Q))
    rep('note     f Hz    T C  level V | THD at start | servo steps | codes f, q | THD %   to 20 kHz | left: detune %  1/Q %')
    rows = pmap(job, [(n, t, l) for t in temps for l in levels for n in notes])
    for r in rows:
        rep('%4d %9.3f  %4.0f   %.2f   |   %6.2f %%   |     %2d %s   | %4d %4d  | %.3f    %.3f    |   %+.3f      %+.3f' % (
            r['note'], r['f'], r['temp'], r['level'], r['thd0'], r['steps'],
            'ok' if r['locked'] else 'NO', r['code_f'], r['code_q'], r['thd'], r['thd20k'],
            100 * r['detune'], 100 * r['damp']))
    worst = max(rows, key=lambda r: r['thd'])
    rep('')
    rep.check(all(r['locked'] for r in rows), 'the servo locked on all %d cases' % len(rows))
    rep.check(worst['thd'] < 1.0, 'worst THD at lock %.3f %% (note %d, %.0f C, %.2f V): under 1 %%' % (
        worst['thd'], worst['note'], worst['temp'], worst['level']))
    save(a.name + '.json', rows)
    return rep.close()


if __name__ == '__main__':
    sys.exit(main())
