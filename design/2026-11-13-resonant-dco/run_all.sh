#!/bin/sh
# Rerun every piece of evidence. Needs: ngspice, python3 with numpy, gcc.
# Optional: arm-none-eabi-gcc (firmware compile check), matplotlib (figures).
# Results go to evidence/results/*.txt; each script exits non-zero if a check fails.
# An hour and three quarters on four cores; `sh run_all.sh quick` (under an hour) skips the three long ones.
cd "$(dirname "$0")"
fail=0
run() { echo; echo "=== $*"; "$@" || fail=1; }
run ngspice -b example/dco.cir
run ngspice -b ideal/rdco.cir
run python3 ideal/budget.py
run python3 bom.py --check
run python3 mcu/notes.py --check
run python3 mcu/pins.py --check
[ -x "$(command -v arm-none-eabi-gcc)" ] && run sh mcu/build.sh
run python3 evidence/models_check.py
run python3 evidence/req1_sine.py
run python3 evidence/req1_sine.py --levels -0.65 --name req1_sine_065
run python3 evidence/req2_reset.py
run python3 evidence/req3_control.py
run python3 evidence/req4_voices.py
run python3 evidence/req5_alias.py
run python3 evidence/req6_pitch.py
run python3 evidence/cv_refresh.py
run python3 evidence/power.py
run python3 evidence/leakage.py
if [ "$1" != quick ]; then
    run python3 evidence/req1_sine.py --all --name req1_sine_all
    run python3 evidence/req1_sine.py --temps 0,50 --name req1_sine_temperature
    run python3 evidence/tolerance.py
fi
if python3 -c "import matplotlib" 2>/dev/null; then
    run python3 evidence/figures.py
    run python3 evidence/walkthrough.py
    run python3 tools/walkthrough_doc.py
fi
echo
[ $fail = 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECKS FAILED: see above and evidence/results/"
exit $fail
