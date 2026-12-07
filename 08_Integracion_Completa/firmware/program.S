.section .text
.global _start

_start:

    # Configurar puntero de pila
    li sp, 0x00030080

    # Direccion de variables
    li s0, 0x00020000

    # Almacenar una variable
    li t0, 0x11223344
    sw t0, 0(s0)

    # Modificar un byte
    li t1, 0xAA
    sb t1, 1(s0)

    # Verificar variable
    lw t2, 0(s0)
    li t3, 0x1122AA44
    bne t2, t3, fail

    # Segunda variable
    li t0, 2026
    sw t0, 4(s0)
    lw t1, 4(s0)
    bne t0, t1, fail

    # Ejecutar subrutina usando la pila
    jal ra, subrutina

    # Verificar dato restaurado
    li t0, 0x1122AA44
    bne t3, t0, fail

    # Verificar puntero de pila restaurado
    li t0, 0x00030080
    bne sp, t0, fail


    # Pruebas de memoria SPI externa
    li s1, 0x00010000

    # Escribir primera palabra
    li t0, 0x12345678
    sw t0, 16(s1)

    # Escribir segunda palabra
    li t0, 0xA5C39E71
    sw t0, 20(s1)

    # Leer y comprobar primera palabra
    lw t1, 16(s1)
    li t0, 0x12345678
    bne t0, t1, fail

    # Leer y comprobar segunda palabra
    lw t1, 20(s1)
    li t0, 0xA5C39E71
    bne t0, t1, fail

    # Sobrescribir segunda palabra
    li t0, 0x80000001
    sw t0, 20(s1)

    lw t1, 20(s1)
    bne t0, t1, fail

    # Verificar independencia de direcciones
    lw t1, 16(s1)
    li t0, 0x12345678
    bne t0, t1, fail

    # Resultado exitoso
    li t0, 0x00400000
    li t1, 0x600D600D
    sw t1, 0(t0)

fin:
    j fin

subrutina:

    # Reservar espacio en la pila
    addi sp, sp, -16

    # Guardar direccion de retorno y dato
    sw ra, 12(sp)
    sw t3, 8(sp)

    # Modificar registro
    li t3, 0

    # Restaurar registros
    lw t3, 8(sp)
    lw ra, 12(sp)

    # Liberar espacio
    addi sp, sp, 16

    ret

fail:
    li t0, 0x00400000
    li t1, 0xBAD00001
    sw t1, 0(t0)

    j fin
