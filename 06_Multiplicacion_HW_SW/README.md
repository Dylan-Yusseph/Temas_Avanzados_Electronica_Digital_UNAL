# Multiplicacion por hardware y software

## Objetivo

Comparar el rendimiento de un multiplicador
dedicado en Verilog frente a una implementacion
en ensamblador RISC-V ejecutada por FemtoRV.

## Algoritmo

Ambas implementaciones utilizan el algoritmo
de desplazamiento y suma (Shift and Add).

El multiplicador hardware recibe dos operandos
de 16 bits y genera un resultado de 32 bits.

## Resultados

Operandos: A = 12, B = 12.
Producto esperado: 144.

| Parametro | Hardware RTL | Hardware post-sintesis | Software |
|---|---:|---:|---:|
| Resultado | 144 | 144 | 144 |
| Ciclos | 13 | 13 | 124 |
| Frecuencia simulada (MHz) | 50 | 50 | 25 |
| Tiempo normalizado a 50 MHz (ns) | 260 | 260 | 2480 |

Factor de aceleracion medido: 9.54.
Reduccion de ciclos: 89.52%.

## Sintesis

- Herramienta: Yosys 0.52.
- Celdas logicas: 423.
- Flip-flops: 92.
- Multiplexores: 32.
- Wires: 309.

## Ejecucion del hardware

    make sim
    make synth
    make sim_post_syn

## Simulacion por software

Se utiliza el procesador FemtoRV32 del
repositorio digital_UN, junto con el firmware
y el banco de pruebas modificado.

La medicion comienza en PC = 0x000030
y termina en PC = 0x000010.

El contador de ciclos permite determinar
la latencia de la rutina mult.

## Evidencias

- Simulaciones originales de septiembre.
- Simulaciones reproducidas en diciembre.
- Formas de onda VCD.
- Firmware RISC-V.
- Registro de sintesis.
- Netlist Verilog.
- Parche de modificaciones originales.

## Referencia del codigo base

https://github.com/cicamargoba/digital_UN

Commit:
9e05b0748e25a1d4ff6376cbc749a29670a31afe

## Aportes de la practica

- Banco de pruebas para medir ciclos hardware.
- Adaptacion del banco de pruebas del procesador.
- Modificacion del archivo de enlazado.
- Comparacion experimental HW/SW.
- Automatizacion de sintesis y simulacion.

## Limitaciones

La comparacion corresponde a los ciclos medidos
para los operandos 12 y 12.

No incluye el coste de comunicacion entre
el procesador y el periferico multiplicador.

Durante la simulacion software se presentaron
advertencias de ancho de puerto del divisor
y capacidad de la BRAM.

La sintesis corresponde a logica generica,
no a una implementacion fisica.

## Conclusion

El multiplicador dedicado requiere menos ciclos
que la rutina software evaluada.

La simulacion post-sintesis conserva el
resultado y los ciclos obtenidos en RTL.
