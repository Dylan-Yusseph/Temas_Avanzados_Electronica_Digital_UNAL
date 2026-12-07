# Practica 12 - Banco de registros OpenRAM

## Objetivo

Sustituir el banco de registros convencional
del procesador FemtoRV32 por una macro SRAM
OpenRAM de 32 palabras de 32 bits.

## Implementacion

- Macro sky130_sram_32x32_1rw1r.
- Puerto 0 de lectura y escritura.
- Puerto 1 de lectura.
- Lectura simultanea de dos operandos.
- Nuevo estado RF_LATCH.
- Proteccion del registro x0.
- Escritura de resultados al finalizar operaciones.
- Conservacion del mecanismo IRQ.

## Arquitectura

```mermaid
flowchart TD
    A[FemtoRV32 + IRQ] --> B[OpenRAM Registros]
    A --> C[SPI unificado]
    A --> D[OpenRAM Pila]
    A --> E[OpenRAM Variables]
    C --> F[SPI Flash]
    C --> G[SPI RAM]
```

## Resultados de simulacion

| Prueba | RTL | Post-sintesis |
|---|---|---|
| Regresion general | PASS | PASS |
| Interrupciones IRQ | PASS | PASS |
| Banco de registros | PASS | PASS |

Resultados: seis simulaciones exitosas.

| Programa | Ciclos | Tiempo simulado |
|---|---:|---:|
| Regresion | 27220 | 544.48 us |
| IRQ | 18759 | 375.26 us |
| Banco de registros | 90540 | 1810.88 us |

## Verificacion del banco de registros

- 32 registros verificados.
- 31 registros modificables.
- Proteccion del registro x0.
- 11 operaciones adicionales verificadas.
- Desplazamientos SLL, SRL y SRA.
- Desplazamientos inmediatos.
- Desplazamientos de cero posiciones.
- 43 palabras verificadas en SPI RAM.
- 92 instrucciones recuperadas desde Flash.
- STATUS final: 0x600D600D.

## Sintesis del procesador

| Parametro | Practica 11 | Practica 12 |
|---|---:|---:|
| Celdas | 5850 | 2849 |
| Wires | 4454 | 2507 |
| Bits de senales | 6185 | 3247 |
| Multiplexores | 2489 | 510 |
| DFFE_NP | 992 | 0 |
| Latches | 0 | 0 |

Reduccion de celdas reportadas: 51.30%.

## Sintesis del SoC

| Parametro | Practica 11 | Practica 12 |
|---|---:|---:|
| Celdas | 6871 | 3864 |
| Wires | 5167 | 3214 |
| Bits de senales | 7720 | 4776 |
| Multiplexores | 2647 | 667 |
| Macros OpenRAM | 2 | 3 |
| Latches | 0 | 0 |

Reduccion de celdas reportadas: 43.76%.

## Reproduccion

Preparar dependencias desde la raiz:

    bash scripts/preparar_dependencias.sh

Desde la carpeta de esta practica:

    bash firmware/compilar.sh
    bash firmware/compilar_irq.sh
    bash firmware/compilar_regfile.sh
    bash synthesis/sintetizar.sh

Desde la carpeta sim:

    make -f Makefile.soc sim SIM=icarus WAVES=1
    make -f Makefile.irq sim SIM=icarus WAVES=1
    make -f Makefile.regfile sim SIM=icarus WAVES=1

Simulaciones post-sintesis:

    make -f Makefile.soc sim_post_syn SIM=icarus WAVES=1
    make -f Makefile.irq sim_post_syn SIM=icarus WAVES=1
    make -f Makefile.regfile sim_post_syn SIM=icarus WAVES=1

## Limitaciones

Se utiliza un modelo funcional de sustitucion
de la macro OpenRAM recuperado del repositorio
de referencia.

Las macros se representan como cajas negras
durante la sintesis.

La reduccion de celdas no equivale directamente
a una reduccion de area fisica.

No se ha realizado una validacion completa
del conjunto de instrucciones RISC-V.

## Referencias

Procesador original:

https://github.com/cicamargoba/femto_UN

Modelos y configuraciones OpenRAM:

https://github.com/dvillamor0/femto_UN

Se conservan las atribuciones y licencias originales.
