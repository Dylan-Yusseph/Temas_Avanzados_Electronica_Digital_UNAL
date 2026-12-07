.section .text
.global _start

_start:

    # Operacion inicial
    addi t0, zero, 37
    addi t1, zero, 5
    add  t2, t0, t1

    # Verificar resultado de la suma
    li t3, 42
    bne t2, t3, error

    # OpenRAM como pila
    li sp, 0x00030080
    addi sp, sp, -4

    sw t2, 0(sp)
    lw t4, 0(sp)

    bne t4, t2, error

    addi sp, sp, 4

    li t5, 0x00030080
    bne sp, t5, error

    # OpenRAM para variables
    li s0, 0x00020000

    li s1, 2026
    sw s1, 0(s0)

    lw s2, 0(s0)
    bne s1, s2, error

    # Memoria SPI RAM externa
    li s3, 0x00010010

    li s4, 0xA5C39E71
    sw s4, 0(s3)

    li s5, 0x80000001
    sw s5, 4(s3)

    # Recuperar ambos datos
    lw s6, 0(s3)
    bne s6, s4, error

    lw s7, 4(s3)
    bne s7, s5, error

    # Verificar que la variable sigue intacta
    lw s2, 0(s0)
    bne s1, s2, error

    # Resultado exitoso
    li t0, 0x00400000
    li t1, 0x600D600D

    sw t1, 0(t0)

fin:
    j fin

error:
    li t0, 0x00400000
    li t1, 0xBAD00001

    sw t1, 0(t0)

    j fin
