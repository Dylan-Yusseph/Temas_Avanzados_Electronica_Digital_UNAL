# Temas Avanzados de Electronica Digital

## Universidad Nacional de Colombia

Maestria en Automatizacion Industrial

Semestre 2026-II

## Descripcion

Este repositorio recopila las practicas desarrolladas,
recuperadas y verificadas durante el curso de Temas
Avanzados de Electronica Digital.

Se aborda el funcionamiento del procesador FemtoRV,
la integracion de memorias, el desarrollo de sistemas
digitales en Verilog, la simulacion funcional, la
sintesis logica y el diseno de circuitos impresos.

## Contenido

| Practica | Descripcion |
|---|---|
| [01](01_Simulacion_FemtoRV) | Simulacion inicial FemtoRV |
| [02](02_SPIRAM) | Controlador y pruebas de memoria SPI RAM |
| [03](03_OpenRAM_Pila) | Instanciacion de OpenRAM como pila |
| [04](04_RAM_Variables) | Memoria RAM para variables |
| [05](05_Integracion_FemtoRV) | Integracion del procesador con OpenRAM |
| [06](06_Multiplicacion_HW_SW) | Comparacion de multiplicacion HW/SW |
| [07](07_Placa_PCB_Altium) | Diseno de placa de pruebas en Altium |
| [08](08_Integracion_Completa) | Integracion completa de memorias |

## Herramientas utilizadas

- Ubuntu Linux.
- Verilog HDL.
- Icarus Verilog 12.0.
- Yosys 0.52.
- GTKWave.
- Python 3.14.
- Cocotb 2.1.0.
- RISC-V GNU Toolchain.
- Modelos de memoria OpenRAM y SKY130.
- Altium Designer 23.
- Git y GitHub.

## Resultados

| Actividad | Resultado |
|---|---|
| Simulacion inicial FemtoRV | 1 prueba inicial exitosa |
| SPIRAM RTL | 3/3 pruebas |
| SPIRAM post-sintesis | 3/3 pruebas |
| OpenRAM como pila | 4/4 pruebas |
| RAM para variables | 5/5 pruebas |
| Integracion FemtoRV RTL | 1/1 prueba |
| Integracion FemtoRV post-sintesis | 1/1 prueba |
| Multiplicacion hardware | 13 ciclos |
| Multiplicacion software | 124 ciclos |
| PCB Altium | 0 violaciones DRC |
| Integracion completa RTL | 1/1 prueba |
| Integracion completa post-sintesis | 1/1 prueba |

## Resultados de sintesis

| Sistema | Celdas genericas |
|---|---:|
| Controlador SPIRAM | 397 |
| Multiplicador hardware | 423 |
| FemtoRV con OpenRAM | 6124 |
| Integracion completa | 6649 |

## Preparacion del entorno

Instalar Icarus Verilog, Yosys, GTKWave, Git,
Python y Cocotb.

Preparar las dependencias externas:

    bash scripts/preparar_dependencias.sh

## Ejecucion de simulaciones

Ejemplo para la integracion completa:

    cd 08_Integracion_Completa/sim
    make SIM=icarus WAVES=1

Simulacion post-sintesis:

    make sim_post_syn SIM=icarus WAVES=1

Cada practica contiene su propia documentacion
e instrucciones de ejecucion.

## Documentacion tecnica

[Diagramas tecnicos de las practicas](docs/Diagramas_Electronica_Digital.pdf)

## Referencias y atribuciones

- https://github.com/cicamargoba/femto_UN
- https://github.com/cicamargoba/digital_UN
- https://github.com/dvillamor0/femto_UN

Consultar DEPENDENCIAS.md para conocer las
versiones, licencias y procedencia del codigo base.

Se diferencia el codigo base de referencia de
las adaptaciones, bancos de prueba, integraciones
y verificaciones realizadas durante las practicas.

Los archivos sujetos a permisos de redistribucion
pendientes se conservan localmente.

## Alcance

Los resultados corresponden a simulaciones
funcionales y sintesis logica generica.

No se acredita fabricacion fisica de circuitos,
generacion propia de macros OpenRAM ni
validacion temporal posterior al layout.

La prueba inicial FemtoRV no contiene aserciones
funcionales activas.

La comparacion HW/SW utiliza diferentes alcances
de medicion y no incluye todos los tiempos de
comunicacion con el periferico.
