.section .text
.global _start
_start:
    li x1, 257
    li x2, 258
    li x3, 259
    li x4, 260
    li x5, 261
    li x6, 262
    li x7, 263
    li x8, 264
    li x9, 265
    li x10, 266
    li x11, 267
    li x12, 268
    li x13, 269
    li x14, 270
    li x15, 271
    li x16, 272
    li x17, 273
    li x18, 274
    li x19, 275
    li x20, 276
    li x21, 277
    li x22, 278
    li x23, 279
    li x24, 280
    li x25, 281
    li x26, 282
    li x27, 283
    li x28, 284
    li x29, 285
    li x30, 286
    li x31, 0x00010000
    addi x0, x0, 123
    sw x0, 0(x31)
    sw x1, 4(x31)
    sw x2, 8(x31)
    sw x3, 12(x31)
    sw x4, 16(x31)
    sw x5, 20(x31)
    sw x6, 24(x31)
    sw x7, 28(x31)
    sw x8, 32(x31)
    sw x9, 36(x31)
    sw x10, 40(x31)
    sw x11, 44(x31)
    sw x12, 48(x31)
    sw x13, 52(x31)
    sw x14, 56(x31)
    sw x15, 60(x31)
    sw x16, 64(x31)
    sw x17, 68(x31)
    sw x18, 72(x31)
    sw x19, 76(x31)
    sw x20, 80(x31)
    sw x21, 84(x31)
    sw x22, 88(x31)
    sw x23, 92(x31)
    sw x24, 96(x31)
    sw x25, 100(x31)
    sw x26, 104(x31)
    sw x27, 108(x31)
    sw x28, 112(x31)
    sw x29, 116(x31)
    sw x30, 120(x31)
    sw x31, 124(x31)

    # Operaciones con dos operandos
    add x5, x1, x2
    sw x5, 128(x31)
    # Desplazamientos inmediatos
    slli x6, x1, 4
    sw x6, 132(x31)
    srli x7, x6, 4
    sw x7, 136(x31)
    li x8, 0x80000000
    srai x9, x8, 4
    sw x9, 140(x31)
    # Desplazamientos por registro
    li x10, 3
    sll x11, x1, x10
    sw x11, 144(x31)
    srl x12, x11, x10
    sw x12, 148(x31)
    sra x13, x8, x10
    sw x13, 152(x31)
    # Verificar x0 en ambos puertos
    add x14, x0, x1
    sw x14, 156(x31)
    add x15, x1, x0
    sw x15, 160(x31)
    # Desplazamientos de cero posiciones
    slli x16, x1, 0
    sw x16, 164(x31)
    sll x17, x1, x0
    sw x17, 168(x31)
    # Resultado final
    li x5, 0x00400000
    li x6, 0x600D600D
    sw x6, 0(x5)
fin:
    j fin
