# Placa de pruebas para el procesador

## Objetivo

Disenar una placa de circuito impreso para
la interconexion y prueba del procesador
digital y sus memorias externas.

## Herramienta de diseno

Altium Designer 23.

## Esquematicos

- Diseno jerarquico del sistema.
- Circuito de alimentacion (POWER).
- Memoria SPI RAM (SPI_RAM).
- Programacion de memoria Flash (FLASH_PROGRAM).
- Interfaz del procesador (TINY_INTERFACE).

## Diseno PCB

El proyecto contiene el archivo editable
PCB.PcbDoc y los esquematicos correspondientes.

## Librerias

Se incluyen las librerias de simbolos,
huellas de componentes, librerias integradas
y modelos tridimensionales STEP.

## Verificacion

Se recuperaron los reportes originales
de Design Rule Check (DRC).

El resultado de estos reportes debe revisarse
antes de considerar el diseno listo para fabricar.

## Apertura del proyecto

Abrir con Altium Designer el archivo:

proyecto/Placa_Pruebas_Procesador/PCB_Project/PCB_Project.PrjPcb

## Observaciones

Se conserva la estructura original del proyecto.

Los historiales automaticos y archivos
temporales se excluyen de GitHub.

La fabricacion y validacion fisica de la placa
no se acreditan mediante esta entrega.

## Resultados del DRC

El reporte original de Altium Designer
presenta los siguientes resultados:

- Evaluaciones de reglas: 17.
- Violaciones detectadas: 0.
- Violaciones exoneradas: 0.
- Redes sin enrutar: 0 violaciones.
- Cortocircuitos: 0 violaciones.

## Parametros de diseno

- Separacion entre conductores: 0.254 mm.
- Ancho preferido de pistas generales: 0.254 mm.
- Ancho preferido de pistas de alimentacion: 0.5 mm.
- Anillo anular minimo: 0.15 mm.
- Perforacion minima: 0.2 mm.
- Perforacion maxima: 4 mm.

El reporte se encuentra en:

evidencias/DRC_PCB.drc

El diseno cumple las reglas verificadas
en el reporte DRC original.

## Archivos disponibles en GitHub

Se incluyen el proyecto editable de Altium,
el diseno PCB, los cinco esquematicos
y los reportes de verificacion DRC.

Las librerias independientes y los modelos
3D externos se conservan localmente,
pendientes de verificar sus permisos.
