#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"

CROSS_COMPILE=${CROSS_COMPILE:-riscv32-unknown-elf-}

"${CROSS_COMPILE}gcc" \
-march=rv32i \
-mabi=ilp32 \
-nostdlib \
-nostartfiles \
-Wl,--no-relax \
-T link.ld \
program.S -o program.elf

"${CROSS_COMPILE}objcopy" \
-O binary program.elf program.bin

"${CROSS_COMPILE}objdump" \
-d program.elf > program.lst
