#!/bin/sh
# Fetch ST's and Arm's device headers for the compile check. They are not in
# the parts library and are not committed here; they come from the vendors'
# own repositories. Nothing fetched is executed: the compiler reads them.
set -e
d="$(dirname "$0")/vendor"
mkdir -p "$d"
st=https://raw.githubusercontent.com/STMicroelectronics/cmsis-device-g4/master/Include
arm=https://raw.githubusercontent.com/ARM-software/CMSIS_5/5.9.0/CMSIS/Core/Include
for f in stm32g474xx.h stm32g4xx.h system_stm32g4xx.h; do curl -sSf -o "$d/$f" "$st/$f"; done
for f in core_cm4.h cmsis_version.h cmsis_compiler.h cmsis_gcc.h mpu_armv7.h; do curl -sSf -o "$d/$f" "$arm/$f"; done
echo "headers in $d"
