# Simulacion inicial del procesador FemtoRV

## Objetivo

Configurar el entorno de simulacion digital
y ejecutar el banco de pruebas inicial del
procesador FemtoRV.

## Herramientas

- Linux Ubuntu.
- Icarus Verilog 12.0.
- Python 3.14.
- Cocotb 2.1.0.
- GTKWave.

## Ejecucion

    cd test
    make SIM=icarus

## Resultados

La simulacion inicial finalizo correctamente.

Se almacenaron las formas de onda VCD
y los resultados de Cocotb en formato XML.

## Codigo base

https://github.com/cicamargoba/femto_UN

Commit:
b28ff83f1ba792a73498959afa75af0b4f40dfb5

Licencia del repositorio base: Apache 2.0.

## Alcance

Esta actividad corresponde a una prueba
inicial del entorno de simulacion.

El banco de pruebas original no contiene
aserciones funcionales activas, por lo cual
no constituye una verificacion completa
del procesador.
