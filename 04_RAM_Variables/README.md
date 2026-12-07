# RAM como memoria para variables

## Objetivo

Instanciar una memoria SRAM OpenRAM para almacenar
variables del procesador FemtoRV.

## Caracteristicas

- Tecnologia SKY130.
- Capacidad direccionable: 64 bytes.
- Organizacion utilizada: 16 palabras de 32 bits.
- Direccion inicial: 0x00020000.
- Direccion final: 0x0002003F.
- Escritura selectiva por bytes.

El modelo de referencia dispone de 32 palabras,
pero se habilitaron 16 segun la configuracion
OpenRAM consultada.

## Resultados

| Prueba | Resultado | Tiempo |
|---|---|---|
| Variables independientes | PASS | 210 ns |
| Actualizacion | PASS | 160 ns |
| Escritura por byte | PASS | 85 ns |
| Capacidad | PASS | 810 ns |
| Limites y habilitacion | PASS | 110 ns |

Tiempo total simulado: 1375 ns.

## Ejecucion

Desde la carpeta sim:

    make SIM=icarus WAVES=1

## Referencia

Modelo OpenRAM utilizado como dependencia externa:

https://github.com/dvillamor0/femto_UN

## Conclusiones

Las cinco pruebas verificaron el funcionamiento
independiente de la memoria para variables.
Queda pendiente su integracion con la CPU y
la validacion posterior a sintesis.
