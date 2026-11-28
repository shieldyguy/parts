#!/usr/bin/env python3
"""Requirement 4: eight voices, controlled from one microcontroller.

1. The pin map: every function the eight voices need is on a pin of the
   STM32G474RET6 that has it, on eight separate timers (mcu/pins.py, checked
   against the datasheet in the parts library).
2. The firmware compiles for that chip (mcu/build.sh), if arm-none-eabi-gcc
   and ST's header are to hand.
3. All eight voices simulated together (sim/system.cir; sim/system33.cir with
   RDCO_CORE=33, where the pin map is mcu/pins_dsp.py) with what they share:
   the centre reference, the bp reset level, the supplies and the mixer. Each
   voice is on its own timer playing a different note, with the DAC codes the
   servo found for that note on a voice alone. Each voice's distortion is
   measured over whole periods of its own timer, and each voice's output is
   searched for the other seven.
"""
import math, shutil, subprocess, sys
import numpy as np
from common import *
import bench, rdco
from req1_sine import nominal_code, Q_ZERO

# Stacked fourths: no note's harmonics fall near another note's fundamental, so
# a line at another voice's pitch in a voice's output is that voice leaking in
# and nothing else.
NOTES = [48, 53, 58, 63, 68, 73, 78, 83]
S33 = bench.CORE33                      # the house 3.3 V core: sim/system33.cir, the dsp-g474 pin map
DECK = os.path.join(ROOT, 'sim', 'system33.cir' if S33 else 'system.cir')
RAW = DECK[:-4] + '.raw'
TSTOP = 0.090 if S33 else 0.055
T_START = 0.035 if S33 else 0.0        # system33 starts unsettled (ngspice finds no operating point for it):
                                        # the shared references and the voices take 25 ms to come to rest, and a
                                        # voice still settling reads as the others leaking into it (-52 dB at 8 ms)


def lock_one(note):
    h = bench.lock(note, nominal_code(rdco.midi_hz(note)) + 8, Q_ZERO - (10 if S33 else 20), iters=10, verbose=False)
    return dict(note=note, code_f=h[-1]['code_f'], code_q=h[-1]['code_q'], thd=h[-1]['thd'],
                locked=bool(h[-1]['locked']))


def edit_resets(text, timers, edge=5e-9):
    import re
    for k, (period, pulse) in enumerate(timers, 1):
        T, w = period / bench.F_TIM, pulse / bench.F_TIM
        n = int(TSTOP / T) + 1
        pat = re.compile(r'^VRST%d\s+reset%d\s+0\s+PULSE\(.*$' % (k, k), re.M)
        assert pat.search(text)
        text = pat.sub(lambda m: 'VRST%d reset%d 0 %s' % (k, k, rdco.reset_pwl(T, w, n, 3.3, edge)), text, count=1)
    return text


def fit(t, v, f_own, others, nh=12):
    """Least-squares split of a voice's output into its own harmonics and
    lines at the other voices' fundamentals."""
    cols = [np.ones_like(t)]
    for n in range(1, nh + 1):
        cols += [np.cos(2 * np.pi * n * f_own * t), np.sin(2 * np.pi * n * f_own * t)]
    for f in others:
        cols += [np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
    a, *_ = np.linalg.lstsq(np.array(cols).T, v, rcond=None)
    amp = lambda i: math.hypot(a[i], a[i + 1])
    own = [amp(1 + 2 * n) for n in range(nh)]
    oth = [amp(1 + 2 * nh + 2 * j) for j in range(len(others))]
    return own, oth


def main():
    rep = Report('req4_voices')
    rep('Requirement 4: eight voices from one microcontroller')
    p = subprocess.run([sys.executable, os.path.join(ROOT, 'mcu', 'pins_dsp.py' if S33 else 'pins.py'), '--check'], capture_output=True, text=True)
    for line in p.stdout.splitlines():
        if line.startswith(('voice timers', 'also used', 'PASS', 'FAIL', 'ERROR')) or 'pins used' in line:
            rep('  ' + line)
    rep.check(p.returncode == 0, 'pin map agrees with the datasheet: eight reset outputs on eight timers')
    if shutil.which('arm-none-eabi-gcc') and os.path.exists(os.path.join(ROOT, 'mcu', 'vendor', 'stm32g474xx.h')):
        b = subprocess.run(['sh', os.path.join(ROOT, 'mcu', 'build.sh')], capture_output=True, text=True)
        rep.check(b.returncode == 0, 'firmware compiles for the STM32G474 against ST\'s header, no warnings')
    else:
        rep('SKIP  firmware compile check (needs arm-none-eabi-gcc and mcu/fetch_headers.sh)')

    rep('')
    rep('All eight voices in one simulation, notes %s:' % NOTES)
    locks = pmap(lock_one, NOTES)
    timers = [bench.note_timer(n) for n in NOTES]
    params = dict(tstop=TSTOP, tstep=min(6 * min(t[1] for t in timers) / bench.F_TIM, 5e-6))
    for k, (lk, (period, pulse)) in enumerate(zip(locks, timers), 1):
        params.update({'f%d' % k: bench.F_TIM / period, 'w%d' % k: pulse / bench.F_TIM,
                       'cvf%d' % k: bench.dac(lk['code_f']), 'cvq%d' % k: bench.dac(lk['code_q']),
                       'cvl%d' % k: bench.dac(bench.LEVEL_CODE)})
    edge = 5e-9
    for attempt in range(12):
        try:
            rdco.run(DECK, params, edit=lambda x: edit_resets(x, timers, edge), timeout=7200)
            d = rdco.read_raw(RAW)
            for k, (period, pulse) in enumerate(timers, 1):
                T = period / bench.F_TIM
                rdco.check_resets(d['time'], d['v(reset%d)' % k], T, pulse / bench.F_TIM, int(TSTOP / T) - 1)
            break
        except rdco.SkippedReset:
            rdco.SKIPS += 1
            params['tstep'] *= 0.5
        except rdco.Stalled:
            edge *= 1.07            # see rdco.Stalled
            params['tstep'] *= 0.93
    os.unlink(RAW)
    t = d['time']
    rep('voice note   f Hz    codes f, q  | THD alone | THD among the eight | largest of the other seven in its output')
    rows = []
    for k, (lk, (period, pulse)) in enumerate(zip(locks, timers), 1):
        T = period / bench.F_TIM
        k0 = max(2, int(math.ceil(T_START / T)))   # the first two periods are start-up
        nper = int(TSTOP / T) - k0
        x = rdco.periods(t, d['v(lp%d)' % k], k0 * T, T, nper, 1024)
        thd = rdco.thd(x, nper) * 100
        # crosstalk: fit over the same stretch
        m = (t >= k0 * T) & (t < (k0 + nper) * T)
        tt = np.linspace(k0 * T, (k0 + nper) * T, 40000, endpoint=False)
        vv = np.interp(tt, t, d['v(lp%d)' % k])
        others = [bench.F_TIM / tm[0] for j, tm in enumerate(timers, 1) if j != k]
        own, oth = fit(tt, vv, 1 / T, others)
        xt = 20 * math.log10(max(oth) / own[0])
        rows.append(dict(voice=k, note=lk['note'], f=1 / T, thd_alone=lk['thd'], thd=thd, crosstalk_db=xt,
                         locked=lk['locked']))
        rep('  %d   %3d  %8.2f   %4d %4d  |  %.3f %%  |      %.3f %%        |  %.0f dB' % (
            k, lk['note'], 1 / T, lk['code_f'], lk['code_q'], lk['thd'], thd, xt))
    m = t > max(0.02, T_START)
    if S33:
        rep('supply current with all eight sounding: %.2f mA from +3V3 (op amps not counted: models draw none)' % (
            1e3 * abs(np.mean(d['i(vp)'][m]))))
        rep('mixer outputs: left %.3f V, right %.3f V peak to peak about VREF' % (
            float(np.ptp(d['v(mol)'][m])), float(np.ptp(d['v(mor)'][m]))))
        tu = np.arange(max(0.02, T_START), TSTOP, 2.5e-6)
        rep('shared nodes while the eight play, rms about their means: VREF %.3f mV, VRS %.3f mV, LEVEL2 %.3f mV' % tuple(
            1e3 * float(np.std(np.interp(tu, t, d[n]))) for n in ('v(vref)', 'v(vrs)', 'v(level2)')))
        rep('  (VREF also takes each reset\'s kick: %.1f mV at most, for well under a microsecond)' % (
            1e3 * float(np.max(np.abs(d['v(vref)'][m] - np.mean(np.interp(tu, t, d['v(vref)'])))))))
    else:
        rep('supply currents with all eight sounding: +%.1f mA from V+, %.1f mA into V-, %.1f mA from the 3.3 V analog rail (op amps not counted: models draw none)' % (
            1e3 * abs(np.mean(d['i(vp)'][m])), 1e3 * abs(np.mean(d['i(vn)'][m])), 1e3 * abs(np.mean(d['i(va)'][m]))))
        rep('mixer output: %.3f V peak to peak about the centre' % float(np.ptp(d['v(mo)'][m])))
    rep('')
    rep.check(all(r['locked'] for r in rows), 'the servo locked each of the eight notes on a voice alone')
    rep.check(max(r['thd'] for r in rows) < 1.0, 'worst voice among the eight: %.3f %% THD' % max(r['thd'] for r in rows))
    rep.check(max(r['crosstalk_db'] for r in rows) < -60, 'other voices in a voice\'s output: %.0f dB at worst' % max(r['crosstalk_db'] for r in rows))
    save('req4_voices.json', rows)
    mo = 0.5 * (d['v(mol)'] + d['v(mor)']) if S33 else d['v(mo)']
    np.savez_compressed(os.path.join(OUT, 'req4_chord.npz'), t=tt_all(t), mo=np.interp(tt_all(t), t, mo))
    return rep.close()


def tt_all(t):
    return np.arange(0.0, TSTOP, 1.0 / 192000.0)


if __name__ == '__main__':
    sys.exit(main())
