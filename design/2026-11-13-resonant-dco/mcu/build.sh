#!/bin/sh
# Compile the firmware for the STM32G474 (Cortex-M4F). This is a compile
# check, not a build you can flash: there is no startup file or linker script
# here. It proves the C is valid and that every register and bit named
# exists in ST's device header. Needs arm-none-eabi-gcc and fetch_headers.sh.
set -e
cd "$(dirname "$0")"
[ -f vendor/stm32g474xx.h ] || ./fetch_headers.sh
flags="-mcpu=cortex-m4 -mthumb -mfpu=fpv4-sp-d16 -mfloat-abi=hard -O2 -std=c99 -Wall -Wextra -Werror -ffreestanding -DSTM32G474xx -Ivendor -I."
arm-none-eabi-gcc $flags -c servo.c -o servo.o
arm-none-eabi-gcc $flags -c rdco_g474.c -o rdco_g474.o
arm-none-eabi-size servo.o rdco_g474.o
echo "PASS: firmware compiles for the STM32G474 with no warnings"
rm -f servo.o rdco_g474.o
