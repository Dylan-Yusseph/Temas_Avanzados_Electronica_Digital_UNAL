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
program_regfile.S -o program_regfile.elf

"${CROSS_COMPILE}objcopy" \
-O binary program_regfile.elf program_regfile.bin

"${CROSS_COMPILE}objdump" \
-d program_regfile.elf > program_regfile.lst
