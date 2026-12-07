# Integracion completa de memorias con FemtoRV

## Objetivo

Integrar el procesador RISC-V FemtoRV32
con memoria SPI externa, memoria OpenRAM
para pila y memoria RAM para variables.

## Mapa de memoria

| Memoria | Direccion base | Capacidad accesible |
|---|---|---|
| ROM | 0x00000000 | 1024 bytes |
| SPIRAM | 0x00010000 | 65536 bytes |
| Variables | 0x00020000 | 64 bytes |
| Pila | 0x00030000 | 128 bytes |

Registro de resultado: 0x00400000.

## Implementacion

Se adapto el controlador SPI para generar
el reloj durante cada transaccion y realizar
transferencias sincronizadas de 64 bits.

Se incorporaron las senales de espera
del controlador SPI al bus del procesador.

## Simulacion RTL

    cd sim
    make SIM=icarus WAVES=1

## Simulacion post-sintesis

    cd sim
    make sim_post_syn SIM=icarus WAVES=1

## Resultados

| Indicador | RTL | Post-sintesis |
|---|---|---|
| Ciclos | 4687 | 4687 |
| Tiempo simulado (ns) | 93820 | 93820 |
| Transacciones SPI | 7 | 7 |
| Pruebas exitosas | 1/1 | 1/1 |

Codigo de exito del firmware: 0x600D600D.

## Sintesis

Herramienta: Yosys 0.52.

- Celdas reportadas: 6649.
- Multiplexores: 2746.
- Latches: 3, provenientes del CPU original.
- Wires: 5097.
- Bits de interconexion: 7548.
- Macros SRAM externas: 2.
- Problemas estructurales: 0.

## Procedencia

CPU base:
https://github.com/cicamargoba/femto_UN

Modelos OpenRAM:
https://github.com/dvillamor0/femto_UN

Consultar DEPENDENCIAS.md en la raiz.

## Alcance

Se verifica el comportamiento mediante
simulacion RTL y post-sintesis generica.

La memoria SPI admite escrituras de
palabras completas de 32 bits.

No se acredita fabricacion fisica,
generacion propia de macros SRAM ni
validacion temporal del circuito fisico.
