.section .text
.global _start

_start:

    addi t0, zero, 37
    addi t1, zero, 5
    add  t2, t0, t1

    lui  t3, 0x400

    sw   t2, 0(t3)

fin:
    j fin
