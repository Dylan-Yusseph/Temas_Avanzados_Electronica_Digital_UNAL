.section .text
.global _start

_start:

    li s0, 0
    li s1, 0

    # Configurar vector de interrupcion
    li t0, 0x100
    csrw mtvec, t0

    # Verificar lectura del CSR
    csrr t1, mtvec
    bne t0, t1, error

    # Escritura en SPI RAM
    li s3, 0x00010010
    li s4, 0xA5C39E71

    sw s4, 0(s3)

resume:

    # Instruccion que debe ejecutarse
    # despues del retorno de la IRQ.

    addi s0, s0, 1

    li t0, 1

    bne s1, t0, error
    bne s0, t0, error

    # Verificar que la escritura termino
    # correctamente antes de atender IRQ.

    lw s5, 0(s3)
    bne s5, s4, error

    # Verificar direccion de retorno.

    la t0, resume
    bne s2, t0, error

    # Resultado exitoso.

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

.org 0x100

handler:

    csrr s2, mepc

    addi s1, s1, 1

    mret
