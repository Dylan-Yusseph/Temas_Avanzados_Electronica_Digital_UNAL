# 13. Generación de memorias OpenRAM en SKY130

## Objetivo

Generar las memorias SRAM utilizadas por el procesador
FemtoRV32 mediante OpenRAM, obtener sus archivos de diseño
físico y verificar su integración funcional en el SoC.

## Herramientas utilizadas

- OpenRAM v1.2.50.
- LibreLane 2.4.2.
- Podman 5.7.0.
- Tecnología SKY130A.
- Magic y Netgen.
- Icarus Verilog 12.0.
- Cocotb 2.1.0.
- Yosys 0.52.
- GTKWave.

Revisión del PDK:

0fe599b2afb6708d281543108caf8310912f54af

Revisión del compilador OpenRAM:

2f7b3866418ac1ce17ad959207a1489033d8c577

## Memorias generadas

| Memoria | Palabras | Bits útiles | Capacidad | Puertos |
|---|---:|---:|---:|---|
| Banco de registros | 32 | 32 | 128 B | 1RW + 1R |
| Pila | 32 | 32 | 128 B | 1RW |
| Variables | 16 | 32 | 64 B | 1RW |

Capacidad lógica total: 320 bytes.

Las memorias de pila y variables incluyen una columna
adicional de reserva que no se utiliza en el procesador.

## Resultados físicos

| Memoria | Ancho (um) | Alto (um) | Área (um²) |
|---|---:|---:|---:|
| Registros | 368.41 | 203.36 | 74919.86 |
| Pila | 310.68 | 160.50 | 49864.14 |
| Variables | 309.60 | 154.65 | 47879.64 |

Área total de macros: 172663.64 um².

Las dimensiones fueron obtenidas de los archivos LEF
generados por OpenRAM.

## Tiempo de generación

| Memoria | Tiempo |
|---|---:|
| Registros | 225.9 s |
| Pila | 153.1 s |
| Variables | 110.7 s |
| Total | 489.7 s |

## Archivos generados

- GDS: representación física de las memorias.
- LEF: dimensiones, terminales y abstracción física.
- SPICE: descripción eléctrica.
- Liberty: caracterización temporal analítica.
- Verilog: modelo funcional.
- HTML: hoja de características.
- Python: configuración de generación.

La caracterización Liberty corresponde a modelos
analíticos en la esquina nominal TT, 1.8 V y 25 °C.
No corresponde a una caracterización SPICE completa.

## Verificación física

| Memoria | Errores DRC | LVS |
|---|---:|---|
| Registros | 0 | FAIL |
| Pila | 119720 | FAIL |
| Variables | 60124 | FAIL |

La generación de archivos físicos fue exitosa.
Sin embargo, se encontraron discrepancias LVS en las
tres memorias y errores DRC en las memorias de un puerto.

Se conservan los informes originales de verificación.
No se desactivaron las comprobaciones DRC ni LVS.

Los resultados requieren investigación adicional antes
de considerar las macros aptas para fabricación.

## Integración funcional

Se incorporaron los modelos Verilog generados al SoC
implementado en la práctica 12.

Se agregó la escala temporal de 1 ns / 1 ps a las copias
de simulación, conservando los modelos originales.

Se ajustó la dirección de la memoria de variables
de cinco a cuatro bits, de acuerdo con sus 16 palabras.

Las cajas negras utilizadas en síntesis fueron creadas
a partir de las interfaces de los modelos generados.

## Resultados de simulación

| Prueba | RTL | Post-síntesis | Ciclos |
|---|---|---|---:|
| Regresión general | PASS | PASS | 27220 |
| Interrupciones IRQ | PASS | PASS | 18759 |
| Banco de registros | PASS | PASS | 90540 |

Total: 6 pruebas exitosas de 6 ejecutadas.

Se verificaron los 32 registros del procesador,
11 operaciones adicionales de la ALU, la protección
del registro x0 y las operaciones de desplazamiento.

Código de finalización correcto: 0x600D600D.

## Resultados de síntesis genérica

- Celdas totales del SoC: 3864.
- Wires: 3214.
- Wire bits: 4776.
- Multiplexores: 667.
- Latches reportados en las estadísticas: 0.
- Macros OpenRAM: 3.

Las macros se representan como cajas negras.
La síntesis todavía no está mapeada completamente
a una biblioteca de celdas estándar SKY130.

## Estructura

- config/: configuraciones de las memorias.
- scripts/: scripts de generación.
- macros/: archivos originales generados.
- evidencias/: registros de generación y DRC/LVS.
- validacion/rtl/: procesador integrado.
- validacion/modelos_sim/: modelos para simulación.
- validacion/blackboxes/: interfaces para síntesis.
- validacion/firmware/: programas de prueba.
- validacion/sim/: bancos de prueba Cocotb.
- validacion/synthesis/: netlists y script de síntesis.
- validacion/evidencias/: resultados y formas de onda.

## Reproducción

El procedimiento requiere el entorno LibreLane,
el PDK SKY130 y la dependencia OpenRAM preparada
mediante el Makefile del repositorio de referencia.

Generación:

    bash scripts/generar_regfile.sh
    bash scripts/generar_stack.sh
    bash scripts/generar_miniram.sh

Simulación RTL:

    cd validacion/sim
    make -f Makefile.soc sim
    make -f Makefile.irq sim
    make -f Makefile.regfile sim

Síntesis:

    cd ..
    bash synthesis/sintetizar.sh

Simulación post-síntesis:

    cd sim
    make -f Makefile.soc sim_post_syn
    make -f Makefile.irq sim_post_syn
    make -f Makefile.regfile sim_post_syn

## Referencias

- OpenRAM: https://github.com/VLSIDA/OpenRAM
- LibreLane: https://github.com/librelane/librelane
- FemtoRV UN: https://github.com/cicamargoba/femto_UN
- Configuraciones y procedimiento de referencia:
  https://github.com/dvillamor0/femto_UN

Revisión de referencia:

90761b265736f8d5d453cda2a2f1c1697db25343

## Conclusiones

Se generaron localmente tres macros SRAM utilizando
OpenRAM y la tecnología SKY130.

La integración de los modelos funcionales generados
permitió conservar los resultados y ciclos de ejecución
de la implementación anterior del procesador.

La validación funcional fue exitosa en RTL y post-síntesis.
La validación física permanece pendiente debido a las
discrepancias DRC y LVS registradas.
