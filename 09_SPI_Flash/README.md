# Practica 09 - Memoria SPI Flash

## Objetivo

Corregir y verificar el controlador SPI Flash del
procesador FemtoRV32 y comprobar la ejecucion de
instrucciones desde una memoria externa simulada.

## Herramientas

- Ubuntu Linux
- Icarus Verilog 12.0
- Cocotb 2.1.0
- Yosys 0.52
- GTKWave
- Toolchain RISC-V RV32I

## Arquitectura

```mermaid
flowchart LR
    A[FemtoRV32] --> B[MappedSPIFlash]
    B <--> C[Memoria Flash simulada]
    A --> D[Registro STATUS]
```

## Identificacion del problema

El controlador original inicializaba su maquina
de estados en START, lo que impedia aceptar una
solicitud inmediata despues del reset.

La simulacion inicial obtuvo dos pruebas exitosas
y una fallida.

## Correccion

Se modifico el estado inicial de START a WAIT_STRB
dentro del bloque de reset.

La modificacion se documenta en el archivo
evidencias/modificaciones.patch.

## Protocolo SPI

- Comando de lectura: 0x03.
- Direccion: 24 bits.
- Datos recibidos: 32 bits.
- Pulsos por transferencia: 64.
- Conversion de direccion de palabra a byte.
- Reordenamiento de bytes para RISC-V little endian.

## Resultados

| Prueba | Original | RTL corregido | Post-sintesis |
|---|---|---|---|
| Lectura Flash | PASS | PASS | PASS |
| Lecturas consecutivas | PASS | PASS | PASS |
| Primera solicitud tras reset | FAIL | PASS | PASS |

## Integracion con FemtoRV32

Se desarrollo el modulo soc_flash.v, sustituyendo
la ROM interna por un controlador de memoria Flash.

El firmware realiza la suma de 37 y 5, almacenando
el resultado en el registro STATUS ubicado en
0x00400000.

Resultados RTL y post-sintesis:

- Resultado obtenido: 42.
- Instrucciones recuperadas: 5.
- Ciclos empleados: 977.
- Frecuencia simulada del sistema: 50 MHz.
- Tiempo total simulado: 19.62 us.
- Pruebas de integracion: 1/1 exitosas.

## Sintesis

| Parametro | Flash | SoC integrado |
|---|---:|---:|
| Celdas genericas | 270 | 5925 |
| Wires | 183 | 4458 |
| Bits de senales | 333 | 6428 |
| Multiplexores | 22 | 2377 |
| Latches | 0 | 3 |

Los tres latches corresponden al nucleo original
FemtoRV32 y quedan pendientes de revision.

## Reproduccion

Desde la carpeta firmware:

    bash compilar.sh

Desde la carpeta sim:

    make sim SIM=icarus WAVES=1
    make sim_post_syn SIM=icarus WAVES=1

Simulacion del sistema integrado:

    make -f Makefile.soc sim SIM=icarus WAVES=1

Simulacion post-sintesis:

    make -f Makefile.soc sim POST_SYN=1 SIM=icarus WAVES=1

## Evidencias

Se incluyen registros de simulacion, resultados XML,
formas de onda FST, modificaciones del controlador,
netlists y reportes de sintesis.

## Alcance

Los resultados corresponden a simulaciones
funcionales y sintesis logica generica.

No constituyen pruebas sobre hardware fisico,
validacion temporal ni implementacion ASIC.

## Referencias

Codigo base del profesor:

https://github.com/cicamargoba/femto_UN

Referencias tecnicas consultadas:

https://github.com/mperezvar/VLSI
https://github.com/dvillamor0/femto_UN
https://github.com/SebastianRodriguez05/femto_UN_Pruebas
https://github.com/dmejiaho/femto_UN_versiones

El codigo base conserva su licencia original.
