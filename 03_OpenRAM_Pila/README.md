# OpenRAM como memoria de pila

## Objetivo

Instanciar una memoria SRAM generada mediante
OpenRAM para utilizarla como memoria de pila
del procesador FemtoRV basado en RISC-V.

## Caracteristicas

- Tecnologia SKY130.
- Capacidad util: 128 bytes.
- Organizacion: 32 palabras de 32 bits.
- Un puerto de lectura y escritura.
- Escritura selectiva por bytes.
- Direccion inicial: 0x00030000.
- Direccion final: 0x0003007F.
- Puntero de pila inicial: 0x00030080.

## Implementacion

Se desarrollo el modulo stack_ram.v, encargado
de instanciar la macro OpenRAM, decodificar
las direcciones y adaptar las señales de
lectura y escritura.

## Verificacion mediante Cocotb

| Prueba | Resultado | Tiempo |
|---|---|---|
| Lectura y escritura | PASS | 60 ns |
| Pila LIFO | PASS | 160 ns |
| Escritura por byte | PASS | 85 ns |
| Limites de memoria | PASS | 160 ns |

Tiempo total simulado: 465 ns.

## Ejecucion

Desde la carpeta sim:

    make SIM=icarus WAVES=1

## Referencias

Modelo OpenRAM utilizado como dependencia externa:

https://github.com/dvillamor0/femto_UN

## Conclusiones

Las cuatro pruebas permitieron verificar el
funcionamiento independiente de la memoria,
incluyendo el almacenamiento, la recuperacion
de datos y el comportamiento LIFO.

Queda pendiente la integracion con el procesador
FemtoRV y la verificacion mediante firmware RISC-V.

La simulacion no constituye una prueba fisica
ni una validacion posterior a sintesis.
