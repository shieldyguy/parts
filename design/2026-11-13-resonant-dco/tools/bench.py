"""The voice as the microcontroller sees it (sim/bench.cir), and the firmware's
servo (mcu/servo.c, compiled for this machine) closed around it.

The servo is given only what the STM32's capture timer would hold: four edge
times in whole 170 MHz ticks. The referee (tools/core.py) looks at the analog
waveforms directly and is never shown to the servo.
"""
import ctypes, math, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdco, core

# Two cores. The default is the 11/13 one (sim/voice.inc: grounded capacitors on
# +-6 V, the chip's 2.048 V reference, a stand-in converter). RDCO_CORE=33 in the
# environment is the house 3.3 V core (sim/voice33.inc: op amp integrators about
# VREF, everything a fraction of the rail, Chris's converter): every script
# that goes through this module then runs on it.
CORE33 = os.environ.get('RDCO_CORE') == '33'
MCU = os.path.join(rdco.ROOT, 'mcu')
F_TIM = 160e6 if CORE33 else 170e6   # the dsp-g474's board layer runs the chip at 160 MHz
RELEASE_EXTRA = 4       # ticks: switch disable 3.6 ns + comparator 16.7 ns
NUDGES = 0              # times lock() had to step off a code pair ngspice would not simulate
if CORE33:
    DECK = os.path.join(rdco.ROOT, 'sim', 'bench33.cir')
    VREFP = 3.3             # the DACs run from the rail
    LEVEL_CODE = 3041       # lp's reset level: 2.450 V, 0.8 V above the centre
    F_PER_CODE, Q_PER_CODE = 0.00238, -0.00059
else:
    DECK = os.path.join(rdco.ROOT, 'sim', 'bench.cir')
    VREFP = 2.048           # VREFBUF, the DACs' reference
    LEVEL_CODE = 448        # lp's reset level in every test unless it says otherwise: 0.224 V, which is
                            # 0.8 V BELOW the centre, so lp is put on the bottom of its swing (see README)
    F_PER_CODE, Q_PER_CODE = 0.0025, -0.00031
VREF = VREFP / 2        # the centre the wave swings about
core.VREF = VREF


class Setup(ctypes.Structure):
    _fields_ = [('period', ctypes.c_uint32), ('release', ctypes.c_uint32),
                ('level', ctypes.c_float), ('d_lp', ctypes.c_float),
                ('d1', ctypes.c_float), ('d2', ctypes.c_float)]


class Capture(ctypes.Structure):
    _fields_ = [('lp_fall', ctypes.c_uint32), ('lp_rise', ctypes.c_uint32),
                ('hi2_fall', ctypes.c_uint32),
                ('hi1_rise', ctypes.c_uint32), ('hi1_fall', ctypes.c_uint32),
                ('lo1_fall', ctypes.c_uint32), ('lo1_rise', ctypes.c_uint32),
                ('lo2_fall', ctypes.c_uint32)]


class Result(ctypes.Structure):
    _fields_ = [('detune', ctypes.c_float), ('damp', ctypes.c_float), ('phi', ctypes.c_float),
                ('have_f', ctypes.c_uint8), ('have_d', ctypes.c_uint8),
                ('slow', ctypes.c_uint8), ('lossy', ctypes.c_uint8)]


class State(ctypes.Structure):
    _fields_ = [('code_f', ctypes.c_int32), ('code_q', ctypes.c_int32),
                ('f_per_code', ctypes.c_float), ('q_per_code', ctypes.c_float),
                ('last_code_f', ctypes.c_int32), ('last_code_q', ctypes.c_int32),
                ('last_detune', ctypes.c_float), ('last_damp', ctypes.c_float),
                ('have_last_f', ctypes.c_uint8), ('have_last_d', ctypes.c_uint8),
                ('locked', ctypes.c_uint8), ('wide', ctypes.c_uint8), ('creep', ctypes.c_uint8),
                ('code_min', ctypes.c_uint16), ('code_max', ctypes.c_uint16)]


def firmware():
    """Build mcu/servo.c for this machine and load it."""
    so = os.path.join(MCU, 'libservo.so')
    src = os.path.join(MCU, 'servo.c')
    if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src):
        subprocess.check_call(['gcc', '-O2', '-Wall', '-std=c99', '-fPIC', '-shared',
                               '-o', so, src, '-lm'])
    lib = ctypes.CDLL(so)
    lib.servo_init.argtypes = [ctypes.POINTER(State), ctypes.c_int32, ctypes.c_int32,
                               ctypes.c_float, ctypes.c_float]
    lib.servo_measure.argtypes = [ctypes.POINTER(Setup), ctypes.POINTER(Capture),
                                  ctypes.POINTER(Result)]
    lib.servo_step.argtypes = [ctypes.POINTER(State), ctypes.POINTER(Result)]
    lib.servo_thresholds.argtypes = [ctypes.POINTER(Setup), ctypes.c_int]
    return lib


def dac(code):
    """A 12-bit DAC on VREF+."""
    return VREFP * int(code) / 4096.0


def note_timer(note):
    """(period in timer ticks, reset pulse in ticks) as mcu/notes.py loads them."""
    f = rdco.midi_hz(note)
    ticks = F_TIM / f
    p = max(1, math.ceil(ticks / 65536.0))
    a = round(ticks / p)
    if a > 65536:
        p += 1
        a = round(ticks / p)
    w = max(1, round(1e-6 * F_TIM / p))
    return p * a, w * p


MEAS = 8        # periods the firmware spends on one measurement: each of the
                # four bp thresholds is set in one period and read in the next


def run(period_ticks, pulse_ticks, code_f, code_q, code_l, code_l2=2048, ncyc=11, ppc=3000,
        deck=DECK, tag='bench', fw=None, resets=None, wide=0, **extra):
    """Simulate ncyc periods. Over the last eight the bp comparator's threshold
    steps through the four values the firmware asks for, two periods each."""
    fw = fw or firmware()
    T = period_ticks / F_TIM
    # The 3.3 V deck does not start settled: ngspice finds no operating point with
    # the capacitors forced onto their reset levels and falls back on a start in
    # which the level's 1 uF is still charging, for about 0.4 ms. So the run is
    # made longer at the front by whole periods covering 0.7 ms, and that
    # stretch is cut off before anything looks at it.
    pre = min(40, int(math.ceil(0.7e-3 / T))) if (CORE33 and resets is None) else 0
    asked, ncyc = ncyc, ncyc + pre
    lvl = dac(code_l)
    # The level may be under the centre: then lp is put on the bottom of its
    # swing instead of the top, everything is the same upside down, and the
    # servo is handed the mirror image (thresholds on the other side, rising
    # and falling edges exchanged).
    sign = 1.0 if lvl >= VREF else -1.0
    su = Setup(int(period_ticks), int(pulse_ticks) + RELEASE_EXTRA, abs(lvl - VREF), 0, 0, 0)
    fw.servo_thresholds(ctypes.byref(su), int(wide))
    q = lambda v: dac(round(v / VREFP * 4096))          # thresholds come from a DAC too
    l2 = dac(code_l2)
    thl = q(lvl - sign * su.d_lp)
    th = [q(l2 + sign * su.d2), q(l2 + sign * su.d1), q(l2 - sign * su.d1), q(l2 - sign * su.d2)]
    k0 = ncyc - MEAS
    if k0 >= 0:
        ts = [(k0 + 2) * T, (k0 + 4) * T, (k0 + 6) * T]
    else:                                   # too short to measure in: leave the threshold where it is
        ts = [(ncyc + 1) * T, (ncyc + 2) * T, (ncyc + 3) * T]
    p = dict(fevent=F_TIM / period_ticks, twin=pulse_ticks / F_TIM, cvf=dac(code_f), cvq=dac(code_q),
             cvl=lvl, level2=l2, thl=thl, thb=th[0], thb1=th[1], thb3=th[2], thb4=th[3],
             ts1=ts[0], ts2=ts[1], ts3=ts[2],
             vref=VREF, tstop=(ncyc + 0.02) * T, tstep=min(T / ppc, 6 * pulse_ticks / F_TIM))
    rail = extra.pop('rail', None)
    if rail is not None:
        # the 3.3 V core: the DACs, VREF and VTOP are all fractions of the rail, so a rail that is off
        # moves every one of them together and the firmware, which thinks in fractions, is not told
        k = rail / VREFP
        for name in ('cvf', 'cvq', 'cvl', 'level2', 'thl', 'thb', 'thb1', 'thb3', 'thb4', 'vref'):
            p[name] *= k
        p.update(vpos=rail, avdd=rail, vtop=2.9 * k * (1 + extra.pop('e_vtop', 0.0)))
    p.update(extra)
    raw = '%s_%d.raw' % (tag, os.getpid())
    with open(deck) as f:
        text = f.read().replace('write bench.raw', 'write ' + raw)
    tmp = os.path.join(os.path.dirname(deck), '%s_%d.cir' % (tag, os.getpid()))
    with open(tmp, 'w') as f:
        f.write(text)
    w = pulse_ticks / F_TIM
    edge = [5e-9]
    if resets is None:
        edit = lambda x: rdco.use_pwl_reset(x, T, w, ncyc, 3.3, edge[0])
    else:
        edit = lambda x: rdco.use_reset_times(x, resets, w, 3.3, edge[0])
    try:
        for attempt in range(12):
            try:
                rdco.run(tmp, p, edit=edit)
                d = rdco.read_raw(os.path.join(os.path.dirname(deck), raw))
                if resets is None:
                    rdco.check_resets(d['time'], d['v(reset)'], T, w, ncyc)
                else:
                    rdco.check_reset_times(d['time'], d['v(reset)'], [r for r in resets if r < p['tstop'] - 2 * w], w)
                break
            except rdco.SkippedReset:
                # ngspice stepped over a reset pulse: not the circuit. Count it and
                # run again with a shorter longest step (it happens when the
                # longest step is many times the pulse width).
                rdco.SKIPS += 1
                if attempt == 11:
                    raise
                p['tstep'] = p['tstep'] * 0.45
            except rdco.Stalled:
                # see rdco.Stalled: run again with the reset edge a hair longer
                # and the longest step a little shorter
                if attempt == 11:
                    raise
                edge[0] *= 1.07
                p['tstep'] = p['tstep'] * 0.93
    finally:
        for fn in (tmp, os.path.join(os.path.dirname(deck), raw)):
            if os.path.exists(fn):
                os.unlink(fn)
    # what the firmware believes it set, after DAC rounding
    su.d_lp = abs(lvl - thl)
    su.d1 = 0.5 * abs(th[1] - th[2])
    su.d2 = 0.5 * abs(th[0] - th[3])
    if pre:
        t = d['time']
        i0 = max(int(np.searchsorted(t, pre * T, side='right')) - 1, 0)
        for k in list(d):
            if isinstance(d[k], np.ndarray) and len(d[k]) == len(t):
                d[k] = d[k][i0:]
        d['time'] = d['time'] - pre * T
    d.update(_T=T, _ncyc=asked, _twin=pulse_ticks / F_TIM, _level=lvl - VREF, _sign=sign,
             _level2=l2 - VREF, _period=period_ticks, _pulse=pulse_ticks, _setup=su)
    return d


def edges(t, v, rising):
    """Times a comparator output crosses half way."""
    hi = v > 0.5
    i = np.nonzero(hi[1:] != hi[:-1])[0]
    i = i[hi[i + 1] == rising]
    return t[i] + (0.5 - v[i]) * (t[i + 1] - t[i]) / (v[i + 1] - v[i])


def captures(d):
    """What the capture registers hold: ticks since each period's reset edge,
    whole ticks, 0 where there was no edge. The firmware reads each bp
    threshold in the second of the two periods it is held for."""
    T, n = d['_T'], d['_ncyc']
    t = d['time']
    rel = d['_twin']
    up = d.get('_sign', 1.0) > 0
    def pick(v, rising, k, lo, hi, last):
        ta = k * T
        e = edges(t, v, rising if up else not rising)
        e = e[(e > ta + lo) & (e < ta + hi)]
        if len(e) == 0:
            return 0
        return int(((e[-1] if last else e[0]) - ta) * F_TIM)
    c = Capture()
    k0 = n - MEAS
    khi2, khi1, klo1, klo2 = k0 + 1, k0 + 3, k0 + 5, k0 + 7
    cb, cl = d['v(cb)'], d['v(cl)']
    c.lp_fall = pick(cl, False, klo2, rel, T / 2, False)
    c.lp_rise = pick(cl, True, klo2, T / 2, T, True)
    c.hi2_fall = pick(cb, False, khi2, T / 2, T, True)
    c.hi1_rise = pick(cb, True, khi1, rel, T, False)
    c.hi1_fall = pick(cb, False, khi1, T / 2, T, True)
    c.lo1_fall = pick(cb, False, klo1, rel, T / 2, False)
    c.lo1_rise = pick(cb, True, klo1, rel, T, False)
    c.lo2_fall = pick(cb, False, klo2, rel, T / 2, False)
    return c


def setup(d):
    return d['_setup']


def referee(d):
    """Bench measurement of the same run: THD and the true mismatch."""
    dd = dict(d)
    return core.measure(dd)


def lock(note, code_f, code_q, code_l=LEVEL_CODE, iters=12, verbose=True, fw=None,
         f_per_code=F_PER_CODE, q_per_code=Q_PER_CODE, **extra):
    """Close the firmware's servo around the circuit from the given starting
    codes. Returns the history: one row per correction."""
    fw = fw or firmware()
    period, pulse = note_timer(note)
    st = State()
    fw.servo_init(ctypes.byref(st), code_f, code_q, f_per_code, q_per_code)
    hist = []
    global NUDGES
    for i in range(iters):
        try:
            d = run(period, pulse, st.code_f, st.code_q, code_l, fw=fw, wide=st.wide, **extra)
        except rdco.Stalled:
            # ngspice could not get through this pair of codes at all, whatever
            # was varied (see rdco.Stalled). That is the simulator, not the
            # voice, and the servo has no stake in any one code: move the
            # frequency code by one, count it, and carry on. The codes it
            # finally locks on are always ones that did simulate.
            NUDGES += 1
            st.code_f += 1 if (NUDGES % 2) else -1
            continue
        su, c, r = setup(d), captures(d), Result()
        fw.servo_measure(ctypes.byref(su), ctypes.byref(c), ctypes.byref(r))
        ref = referee(d)
        row = dict(i=i, code_f=st.code_f, code_q=st.code_q, wide=int(st.wide), est_detune=r.detune, est_damp=r.damp,
                   have_f=r.have_f, have_d=r.have_d, slow=r.slow, lossy=r.lossy, phi=r.phi,
                   true_detune=ref['detune'], true_damp=ref['damp'], thd=ref['thd'],
                   thd20k=ref['thd20k'],
                   cap=(c.lp_fall, c.lp_rise, c.hi2_fall, c.hi1_rise, c.hi1_fall, c.lo1_fall, c.lo1_rise,
                        c.lo2_fall),
                   fund=ref['fund'], ref=ref)
        hist.append(row)
        if verbose:
            print('  %2d  codes f %4d q %4d %s| servo sees detune %s damp %s | bench: detune %+.3f %% damp %+.3f %% THD %.3f %%%s' % (
                i, row['code_f'], row['code_q'], 'wide ' if row['wide'] else 'close',
                ('%+.3f %%' % (100 * r.detune)) if r.have_f else ('slow    ' if r.slow else '   -    '),
                ('%+.3f %%' % (100 * r.damp)) if r.have_d else ('lossy   ' if r.lossy else '   -    '),
                100 * ref['detune'], 100 * ref['damp'], ref['thd'], '  locked' if st.locked else ''))
        fw.servo_step(ctypes.byref(st), ctypes.byref(r))
        row['locked'] = bool(st.locked)
        if st.locked:
            break
    return hist


if __name__ == '__main__':
    note = int(sys.argv[1]) if len(sys.argv) > 1 else 69
    cf = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    cq = int(sys.argv[3]) if len(sys.argv) > 3 else 3560
    print('note %d (%.3f Hz), starting from codes f=%d q=%d' % (note, rdco.midi_hz(note), cf, cq))
    lock(note, cf, cq)
