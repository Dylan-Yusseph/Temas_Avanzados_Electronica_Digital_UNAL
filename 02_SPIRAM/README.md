# Memoria SPIRAM

## Objetivo

Evaluar y corregir el funcionamiento del controlador
de memoria SPIRAM del procesador FemtoRV mediante
simulaciones RTL y pruebas automatizadas con Cocotb.

## Herramientas utilizadas

- Linux
- Icarus Verilog 12.0
- Cocotb 2.1.0
- Python 3.14
- GTKWave

## Desarrollo

Se tomó como punto de partida el módulo
MappedSPIRAM.v del repositorio digital del profesor.

Inicialmente se realizaron pruebas de transmisión
y recepción de datos mediante el protocolo SPI.

Se identificó un error durante la lectura de una
palabra de 32 bits:

- Dato esperado: 0xA5C39E71
- Dato recibido: 0x25C39E71

Se modificó el estado RECEIVE de la máquina de
estados para ajustar el muestreo de MISO y completar
la recepción de los 32 bits.

## Resultados

Después de la modificación se realizaron tres pruebas:

| Prueba | Resultado |
|---|---|
| Escritura SPI | PASS |
| Lectura SPI | PASS |
| Memoria integrada | PASS |

Se verificó la escritura, lectura y sobrescritura
de datos en diferentes direcciones utilizando un
modelo de memoria implementado en Python.

Tiempo total simulado: 86.66 us.

## Ejecución

Desde la carpeta sim:

    make SIM=icarus WAVES=1

## Evidencias

En la carpeta evidencias se encuentran los registros
de simulación, resultados XML, formas de onda FST
y modificaciones realizadas.

## Conclusiones

La modificación del controlador permitió recuperar
correctamente los datos evaluados en las pruebas.
Las tres pruebas automatizadas fueron exitosas.

Los resultados corresponden a una simulación RTL
con un modelo de memoria SPI, no a una prueba
sobre un dispositivo físico.

## Referencia

https://github.com/cicamargoba/femto_UN

El código base conserva su licencia original.

## Sintesis logica con Yosys

- Version: Yosys 0.52.
- Celdas logicas: 397.
- Flip-flops: 127.
- Multiplexores: 50.
- Wires: 273.
- Problemas detectados: 0.

La maquina de estados fue recodificada
mediante una representacion one-hot.

## Simulacion post-sintesis

| Prueba | RTL | Post-sintesis |
|---|---|---|
| Escritura SPI | PASS | PASS |
| Lectura SPI | PASS | PASS |
| Memoria integrada | PASS | PASS |

Tiempo total simulado: 86660 ns.

Para ejecutar la simulacion post-sintesis:

    make sim_post_syn SIM=icarus WAVES=1

Los resultados demuestran que el circuito
sintetizado conserva el comportamiento
funcional evaluado en la simulacion RTL.

La sintesis corresponde a celdas logicas
genericas, sin mapeo fisico a SKY130.
