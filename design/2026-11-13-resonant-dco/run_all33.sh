#!/bin/sh
# Rerun every piece of evidence on the board's voice: the house 3.3 V core (sim/voice33.inc,
# channel33.inc, system33.cir), Chris's exponential converter, the dsp-g474's 160 MHz timer clock.
# Results go to evidence/results33/*.txt; each script exits non-zero if a check fails.
# `sh run_all33.sh quick` skips the three long ones (all 128 notes, the tolerance units, the sound files).
cd "$(dirname "$0")"
export RDCO_CORE=33
fail=0
run() { echo; echo "=== $*"; "$@" || fail=1; }
run python3 mcu/notes.py --check
run python3 mcu/pins_dsp.py --check
run python3 evidence/req1_sine.py
run python3 evidence/req2_reset.py
run python3 evidence/req3_control.py
run python3 evidence/req4_voices.py
run python3 evidence/req5_alias.py
run python3 evidence/req6_pitch.py
run python3 evidence/leakage.py
run python3 evidence/offset33.py
if [ "$1" != quick ]; then
    run python3 evidence/req1_sine.py --all --name req1_sine_all
    run python3 evidence/tolerance.py
    run python3 audio/render.py
fi
echo
[ $fail = 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECKS FAILED: see above and evidence/results33/"
exit $fail
