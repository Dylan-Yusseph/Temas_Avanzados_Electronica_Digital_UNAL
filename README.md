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


## 09. Memoria SPI Flash

[Ver practica 09](09_SPI_Flash/README.md)

Correccion del controlador SPI Flash, verificacion
de la primera solicitud despues del reset e
integracion con el procesador FemtoRV32.

Resultados:

- RTL del controlador: 3/3 pruebas exitosas.
- Post-sintesis: 3/3 pruebas exitosas.
- Integracion RTL y post-sintesis: 2/2.
- Firmware ejecutado desde Flash: resultado 42.
- Sintesis del SoC: 5925 celdas genericas.

## 10. Controlador SPI unificado

[Ver practica 10](10_SPI_Unificado/README.md)

Integracion del procesador FemtoRV32 con memoria
Flash, SPI RAM, OpenRAM de pila y variables.

- Bus SPI compartido.
- Implementacion WREN.
- Cuatro pruebas finales exitosas.
- 38 instrucciones ejecutadas desde Flash.
- STATUS final: 0x600D600D.
- Sintesis del SoC: 6574 celdas reportadas.

## 11. Interrupciones IRQ

[Ver practica 11](11_Interrupciones_IRQ/README.md)

Implementacion experimental de interrupciones
externas en FemtoRV32.

- Eliminacion de tres latches.
- Registros mtvec y mepc.
- Instrucciones CSR y MRET.
- Interrupcion durante transferencia SPI RAM.
- Cinco pruebas exitosas.
- CPU con IRQ: 5850 celdas.
- SoC integrado: 6871 celdas.
- Cero latches.

## 12. Banco de registros OpenRAM

[Ver practica 12](12_Banco_Registros_OpenRAM/README.md)

Sustitucion del banco de registros del procesador
por una macro OpenRAM de 32 x 32 bits.

- Seis simulaciones exitosas.
- 32 registros verificados.
- 11 operaciones adicionales verificadas.
- Proteccion de x0.
- CPU: 2849 celdas.
- SoC: 3864 celdas.
- Reduccion de celdas del SoC: 43.76%.
- Tres macros OpenRAM.
- Cero latches.

## 13. Generación de memorias OpenRAM

Generación de tres macros SRAM en SKY130, integración
funcional con FemtoRV32 y validación RTL y post-síntesis.

- Capacidad lógica total: 320 bytes.
- Área total de macros: 172663.64 um².
- Simulaciones exitosas: 6/6.
- Verificación física DRC/LVS con limitaciones documentadas.

[Consultar práctica 13](13_Generacion_OpenRAM/README.md)
