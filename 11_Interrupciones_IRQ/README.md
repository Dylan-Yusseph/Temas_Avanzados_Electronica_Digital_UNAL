# Practica 11 - Interrupciones IRQ

## Objetivo

Implementar un mecanismo de interrupciones externas
en el procesador FemtoRV32 y corregir los latches
inferidos en el diseno original.

## Correccion del procesador

Se identificaron tres latches asociados a:

- mem_rstrb
- aluWr
- writeBack

Se corrigio el bloque combinacional mediante
asignaciones por defecto y asignaciones bloqueantes.

Resultado de sintesis: cero latches.

## Implementacion IRQ

Se incorporaron los siguientes elementos:

- Entrada externa irq.
- Sincronizador de dos etapas.
- Deteccion de flanco ascendente.
- Registro de interrupcion pendiente.
- CSR mtvec (0x305).
- CSR mepc (0x341).
- Instrucciones CSRRW y CSRRS para estos CSR.
- Instruccion MRET.
- Bloqueo de interrupciones anidadas.

## Arquitectura

```mermaid
flowchart TD
    A[IRQ externa] --> B[Sincronizador]
    B --> C[IRQ pendiente]
    C --> D[FemtoRV32]
    D --> E[MTVEC]
    D --> F[MEPC]
    D --> G[SPI unificado]
    G --> H[Flash]
    G --> I[SPI RAM]
    D --> J[OpenRAM Pila]
    D --> K[OpenRAM Variables]
```

## Verificacion funcional

Se genero una interrupcion durante una operacion
de escritura en la memoria SPI RAM.

El procesador finalizo la transferencia antes
de ejecutar la rutina de interrupcion.

Posteriormente retorno al programa principal
mediante la instruccion MRET.

## Resultados

| Parametro | RTL | Post-sintesis |
|---|---|---|
| MTVEC | 0x00000100 | 0x00000100 |
| MEPC | 0x0000002C | 0x0000002C |
| Ciclos IRQ | 18732 | 18732 |
| Tiempo IRQ | 374.72 us | 374.72 us |
| STATUS | 0x600D600D | 0x600D600D |
| Prueba IRQ | PASS | PASS |
| Regresion | PASS | PASS |

La prueba de regresion conserva los resultados
de la practica 10:

- 38 instrucciones recuperadas desde Flash.
- 27182 ciclos.
- Tiempo simulado: 543.72 us.
- Verificacion de SPI RAM, pila y variables.

## Sintesis

| Parametro | CPU con IRQ | SoC |
|---|---:|---:|
| Celdas | 5850 | 6871 |
| Wires | 4454 | 5167 |
| Bits de senales | 6185 | 7720 |
| Multiplexores | 2489 | 2647 |
| Latches | 0 | 0 |
| Macros OpenRAM | 0 | 2 |

## Reproduccion

Preparar dependencias desde la raiz del repositorio:

    bash scripts/preparar_dependencias.sh

Desde la carpeta de esta practica:

    bash firmware/compilar.sh
    bash firmware/compilar_irq.sh
    bash synthesis/sintetizar.sh

Desde la carpeta sim:

    make -f Makefile.irq sim SIM=icarus WAVES=1
    make -f Makefile.irq sim_post_syn SIM=icarus WAVES=1

Pruebas de regresion:

    make -f Makefile.soc sim SIM=icarus WAVES=1
    make -f Makefile.soc sim_post_syn SIM=icarus WAVES=1

## Alcance y limitaciones

Implementacion experimental de interrupciones.
No corresponde a una implementacion completa
de la arquitectura privilegiada RISC-V.

No se implementan todos los CSR ni se verifican
todas las posibles secuencias de interrupciones.

Las macros OpenRAM se utilizan como cajas negras
durante la sintesis.

No se realizaron pruebas fisicas ni analisis
temporal del circuito.

## Referencias

Codigo base del procesador:

https://github.com/cicamargoba/femto_UN

Modelos OpenRAM:

https://github.com/dvillamor0/femto_UN

Referencias tecnicas:

https://github.com/SebastianRodriguez05/femto_UN_Pruebas
https://github.com/dmejiaho/femto_UN_versiones

Se mantienen las atribuciones y licencias originales.
