# Practica 10 - Controlador SPI unificado

## Objetivo

Implementar un controlador SPI compartido para
las memorias Flash y RAM externas e integrarlo
con el procesador FemtoRV32 y las memorias OpenRAM.

## Arquitectura

```mermaid
flowchart TD
    A[FemtoRV32] --> B[MappedSPIBus]
    B --> C[SPI Flash]
    B --> D[SPI RAM]
    A --> E[OpenRAM Pila]
    A --> F[OpenRAM Variables]
    A --> G[STATUS]
```

## Caracteristicas

- Reloj SPI compartido.
- Lineas MOSI y MISO compartidas.
- Seleccion independiente de Flash y RAM.
- Comandos READ 0x03 y WRITE 0x02.
- Habilitacion WREN 0x06 configurable.
- Frecuencia simulada del sistema: 50 MHz.
- Frecuencia SPI: 5 MHz.
- Transferencias de 32 bits.

## Mapa de memoria

| Dispositivo | Direccion |
|---|---|
| Flash | 0x00000000 - 0x0000FFFF |
| SPI RAM | 0x00010000 - 0x0001FFFF |
| Variables | 0x00020000 - 0x0002003F |
| Pila | 0x00030000 - 0x0003007F |
| STATUS | 0x00400000 |

## Resultados de simulacion

| Prueba | RTL | Post-sintesis |
|---|---|---|
| Controlador SPI compartido | PASS | PASS |
| Sistema integrado | PASS | PASS |

Resultados del sistema integrado:

- 38 instrucciones recuperadas desde Flash.
- 27182 ciclos de reloj.
- Tiempo simulado: 543.72 us.
- Dos operaciones WREN.
- Dos escrituras SPI RAM.
- Dos lecturas SPI RAM.
- Verificacion de pila y variables.
- STATUS final: 0x600D600D.

## Resultados de sintesis

| Parametro | Controlador | SoC |
|---|---:|---:|
| Celdas reportadas | 736 | 6574 |
| Wires | 491 | 4934 |
| Bits de senales | 806 | 7418 |
| Multiplexores | 93 | 2512 |
| Latches | 0 | 3 |
| Macros OpenRAM | 0 | 2 |

## Comparacion

Los controladores independientes sumaban 667
celdas genericas. El controlador unificado
utiliza 736 celdas, incluyendo la logica WREN.

Las senales externas SPI se reducen de ocho
a cinco, equivalente a una reduccion del 37.5%.

## Reproduccion

Preparar las dependencias OpenRAM desde la raiz:

    bash scripts/preparar_dependencias.sh

Compilar el firmware:

    bash firmware/compilar.sh

Generar los netlists:

    bash synthesis/sintetizar.sh

Desde la carpeta sim:

    make sim SIM=icarus WAVES=1
    make sim_post_syn SIM=icarus WAVES=1
    make -f Makefile.soc sim SIM=icarus WAVES=1

Para el sistema post-sintesis:

    make -f Makefile.soc sim_post_syn SIM=icarus WAVES=1

## Alcance y limitaciones

Las pruebas son funcionales y utilizan modelos
simulados de memoria.

La configuracion RAM_WREN=1 fue verificada.
La configuracion sin WREN queda pendiente.

Las macros OpenRAM se representan como cajas
negras durante la sintesis logica.

No se realizaron pruebas fisicas, analisis
temporal ni implementacion ASIC.

## Referencias

Codigo base FemtoRV32:

https://github.com/cicamargoba/femto_UN

Modelos OpenRAM:

https://github.com/dvillamor0/femto_UN

Referencias tecnicas:

https://github.com/SebastianRodriguez05/femto_UN_Pruebas
https://github.com/dmejiaho/femto_UN_versiones
https://github.com/mperezvar/VLSI

Se conservan las licencias y atribuciones
correspondientes al codigo reutilizado.
