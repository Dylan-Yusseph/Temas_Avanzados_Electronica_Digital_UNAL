# Integracion de memorias con FemtoRV

## Objetivo

Integrar las memorias OpenRAM de pila y variables
con el procesador FemtoRV32 y verificar su
funcionamiento mediante firmware RISC-V.

## Mapa de memoria

| Memoria | Direccion inicial | Capacidad |
|---|---|---|
| ROM de instrucciones | 0x00000000 | 1024 bytes |
| RAM de variables | 0x00020000 | 64 bytes |
| RAM de pila | 0x00030000 | 128 bytes |

El puntero de pila inicial se configura en
0x00030080.

## Desarrollo

Se implemento un modulo de integracion con
decodificacion de direcciones, multiplexacion
de datos y control de tiempos de lectura.

El programa en ensamblador RISC-V realiza
operaciones de almacenamiento, lectura,
modificacion de bytes y llamadas a subrutinas.

## Resultados

- Prueba de integracion: PASS.
- Ciclos registrados: 125.
- Tiempo total simulado: 2580 ns.
- Periodo del reloj: 20 ns.
- Frecuencia simulada: 50 MHz.
- Registro de estado final: 0x600D600D.

Se verifico la restauracion de los datos,
la direccion de retorno y el puntero de pila.

## Herramientas

- Icarus Verilog 12.0.
- Cocotb 2.1.0.
- GNU Toolchain RISC-V.
- GTKWave.

## Ejecucion

Desde la carpeta sim:

    make SIM=icarus WAVES=1

## Alcance

La verificacion corresponde a una simulacion RTL
con una ROM de instrucciones y modelos OpenRAM.

No incluye todavia la integracion de la SPI Flash,
la SPIRAM externa ni la validacion fisica del ASIC.

## Referencias

Procesador base:
https://github.com/cicamargoba/femto_UN

Modelos OpenRAM de referencia:
https://github.com/dvillamor0/femto_UN

## Sintesis logica con Yosys

- Version: Yosys 0.52.
- Celdas totales: 6124.
- Wires: 4723.
- Macros OpenRAM conservadas: 2.
- Problemas estructurales reportados: 0.

| Modulo | Celdas |
|---|---:|
| FemtoRV32 | 5548 |
| Logica de integracion | 515 |
| Stack RAM | 30 |
| Variables RAM | 31 |
| Total | 6124 |

Las macros OpenRAM se conservaron como blackboxes
durante la sintesis.

## Simulacion post-sintesis

| Parametro | RTL | Post-sintesis |
|---|---|---|
| Resultado | PASS | PASS |
| Ciclos registrados | 125 | 125 |
| Tiempo simulado | 2580 ns | 2580 ns |
| Estado final | 0x600D600D | 0x600D600D |

Para ejecutar:

    make sim_post_syn SIM=icarus WAVES=1

## Observaciones

Yosys identifico tres latches en el codigo
original del procesador, asociados a mem_rstrb,
aluWr y writeBack.

La simulacion post-sintesis fue exitosa utilizando
los modelos de comportamiento de las memorias.

La sintesis es de logica generica y no constituye
una implementacion fisica en tecnologia SKY130.

## Conclusion final

El sistema sintetizado conserva el comportamiento
funcional evaluado antes de la sintesis.

Se verifico la ejecucion del firmware RISC-V,
el almacenamiento de variables, la escritura
selectiva por bytes y el uso de la memoria de pila.
