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

---

## Actualización del diseño y documentación

Fecha de verificación: 7 de diciembre de 2026.

Se complementó el proyecto de Altium Designer mediante
la exportación de archivos de fabricación, documentación
técnica y evidencias del diseño de la placa.

### Características de la PCB

| Parámetro | Descripción |
|---|---|
| Software | Altium Designer |
| Capas de cobre | 2 |
| Dimensiones aproximadas | 60.17 x 72.59 mm |
| Alimentación nominal | 3.3 V |
| Memoria Flash | W25Q64JVSSIQ |
| Memoria F-RAM | FM25V02-G |
| Multiplexor | CD74HC4053M |
| Buffer | SN74HC125N |
| Puntos de prueba | 11 |
| Agujeros de montaje | 4 |
| Comunicación | SPI y UART |

### Diseño jerárquico

![Diseño jerárquico](evidencias/capturas/01_Diseno_jerarquico.webp)

### Interfaz TinyTapeout

![Tiny Interface](evidencias/capturas/02_TINY_INTERFACE.png)

### Circuito de programación de memoria Flash

![Flash Program](evidencias/capturas/03_FLASH_PROGRAM.png)

### Memoria F-RAM SPI

![SPI RAM](evidencias/capturas/04_SPI_RAM.png)

### Circuito de alimentación

![Power](evidencias/capturas/05_POWER.png)

## Diseño de la PCB

### Vista general 2D

![PCB 2D](evidencias/capturas/06_PCB_2D_general.webp)

### Capa superior

![Top Layer](evidencias/capturas/10_Top_Layer.png)

### Capa inferior

![Bottom Layer](evidencias/capturas/11_Bottom_Layer.webp)

## Modelo tridimensional

### Vista isométrica

![PCB isométrica](evidencias/capturas/08_PCB_3D_isometrica.webp)

### Vista superior

![PCB superior](evidencias/capturas/07_PCB_3D_superior.webp)

### Vista inferior

![PCB inferior](evidencias/capturas/09_PCB_3D_inferior.webp)

## Verificación de reglas de diseño

Se ejecutó el Design Rule Check de Altium Designer.

| Resultado | Cantidad |
|---|---:|
| Violaciones de reglas | 0 |
| Advertencias | 0 |

![Resultado DRC](evidencias/capturas/12_DRC_0_violaciones.webp)

[Consultar informe DRC](evidencias/DRC_07_12_2026.drc)

### Dimensiones de la placa

![Medición](evidencias/capturas/13_Medicion_PCB.webp)

## Archivos de fabricación

Se exportaron los archivos Gerber X2 correspondientes
a las capas de cobre, máscaras antisoldantes,
serigrafía, pasta de soldadura superior y contorno.

También se generaron los archivos NC Drill para
perforaciones metalizadas y no metalizadas.

[Consultar archivos de fabricación](fabricacion/)

### Verificación en CAMtastic

Los archivos de perforación fueron importados
sobre los Gerber obtenidos del diseño.

La importación reportó cero errores y cero
advertencias. La inspección visual no mostró
desplazamientos evidentes entre pads y perforaciones.

![Verificación CAM](evidencias/capturas/14_CAMtastic_Gerber_y_NC_Drill.png)

![Informe de importación](evidencias/capturas/15_Informe_importacion_NC_Drill.png)

## Documentación técnica

- [Esquemáticos en PDF](documentacion/Esquematicos_PCB_FemtoRV.pdf)
- [Lista de materiales BOM](documentacion/BOM_PCB_FemtoRV.xlsx)
- [Todas las capturas](evidencias/capturas/)

Se generó adicionalmente un modelo STEP completo
de la placa, conservado localmente mientras se
verifican los permisos de redistribución de los
modelos tridimensionales de terceros.

## Conclusiones y limitaciones

Se desarrolló una PCB de dos capas para facilitar
las pruebas del procesador FemtoRV y sus memorias
externas.

La verificación DRC no reportó violaciones de las
reglas configuradas y se realizó una comprobación
visual de los archivos de fabricación.

La placa todavía no ha sido fabricada ni sometida
a pruebas eléctricas reales. Queda pendiente la
verificación definitiva de compatibilidad con
la asignación de pines del procesador integrado.

