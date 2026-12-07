#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"

CROSS_COMPILE=${CROSS_COMPILE:-riscv32-unknown-elf-}

"${CROSS_COMPILE}gcc" \
-march=rv32i_zicsr \
-mabi=ilp32 \
-nostdlib \
-nostartfiles \
-Wl,--no-relax \
-T link.ld \
program_irq.S -o program_irq.elf

"${CROSS_COMPILE}objcopy" \
-O binary program_irq.elf program_irq.bin

"${CROSS_COMPILE}objdump" \
-d program_irq.elf > program_irq.lst

"${CROSS_COMPILE}nm" \
-n program_irq.elf > program_irq.sym
