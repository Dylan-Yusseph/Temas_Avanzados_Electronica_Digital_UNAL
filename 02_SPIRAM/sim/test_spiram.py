import cocotb
from cocotb.clock import Clock
from cocotb.triggers import (
    RisingEdge, FallingEdge, ReadOnly, with_timeout
)


async def inicializar(dut):
    dut.reset.value = 0
    dut.rd.value = 0
    dut.wr.value = 0
    dut.word_address.value = 0
    dut.wdata.value = 0
    dut.MISO.value = 0

    cocotb.start_soon(
        Clock(dut.clk, 10, unit="ns").start()
    )

    for _ in range(5):
        await RisingEdge(dut.clk)

    dut.reset.value = 1
    await FallingEdge(dut.CLK)


async def solicitar(dut, lectura, direccion, dato=0):
    for _ in range(2):
        await RisingEdge(dut.clk)

    dut.word_address.value = direccion
    dut.wdata.value = dato
    dut.rd.value = int(lectura)
    dut.wr.value = int(not lectura)

    await RisingEdge(dut.clk)

    dut.rd.value = 0
    dut.wr.value = 0


async def capturar_bits(dut, cantidad):
    resultado = 0

    for _ in range(cantidad):
        await RisingEdge(dut.CLK)
        await ReadOnly()

        assert int(dut.CS_N.value) == 0

        resultado = (
            (resultado << 1) | int(dut.MOSI.value)
        )

    return resultado


async def capturar_escritura(dut):
    await FallingEdge(dut.CS_N)
    return await capturar_bits(dut, 64)


async def responder_lectura(dut, dato):
    await FallingEdge(dut.CS_N)
    encabezado = await capturar_bits(dut, 32)

    for bit in range(31, -1, -1):
        await FallingEdge(dut.CLK)
        dut.MISO.value = (dato >> bit) & 1
        await RisingEdge(dut.CLK)

    return encabezado


async def esperar_fin(dut):
    for _ in range(1000):
        await RisingEdge(dut.clk)

        if (
            int(dut.rbusy.value) == 0
            and int(dut.wbusy.value) == 0
            and int(dut.CS_N.value) == 1
        ):
            return

    raise AssertionError("Tiempo de espera agotado")


@cocotb.test()
async def prueba_escritura(dut):
    await inicializar(dut)

    direccion = 0x0010
    dato = 0x12345678

    monitor = cocotb.start_soon(
        capturar_escritura(dut)
    )

    await solicitar(dut, False, direccion, dato)

    trama = await with_timeout(monitor, 100, "us")
    await esperar_fin(dut)

    esperado = (0x02 << 56) | (direccion << 32) | dato

    dut._log.info(f"Trama esperada: 0x{esperado:016X}")
    dut._log.info(f"Trama recibida: 0x{trama:016X}")

    assert trama == esperado, "Error de escritura SPI"


@cocotb.test()
async def prueba_lectura(dut):
    await inicializar(dut)

    direccion = 0x0010
    esperado = 0xA5C39E71

    memoria = cocotb.start_soon(
        responder_lectura(dut, esperado)
    )

    await solicitar(dut, True, direccion)

    encabezado = await with_timeout(memoria, 100, "us")
    await esperar_fin(dut)

    recibido = int(dut.rdata.value)

    dut._log.info(f"Dato esperado: 0x{esperado:08X}")
    dut._log.info(f"Dato recibido: 0x{recibido:08X}")

    assert encabezado == (0x03000000 | direccion)
    assert recibido == esperado, "Error de lectura SPI"


async def modelo_memoria_spi(dut, memoria):
    await FallingEdge(dut.CS_N)

    trama = await capturar_bits(dut, 32)
    comando = (trama >> 24) & 0xFF
    direccion = trama & 0xFFFFFF

    if comando == 0x02:
        dato = await capturar_bits(dut, 32)

        for i in range(4):
            memoria[direccion + i] = (
                dato >> (24 - 8*i)
            ) & 0xFF

    elif comando == 0x03:
        dato = 0

        for i in range(4):
            dato = (dato << 8) | memoria.get(
                direccion + i, 0
            )

        for bit in range(31, -1, -1):
            await FallingEdge(dut.CLK)
            dut.MISO.value = (dato >> bit) & 1
            await RisingEdge(dut.CLK)

    else:
        raise AssertionError("Comando SPI incorrecto")

    return comando, direccion


async def transaccion(dut, memoria, lectura,
                      direccion, dato=0):

    await FallingEdge(dut.CLK)

    modelo = cocotb.start_soon(
        modelo_memoria_spi(dut, memoria)
    )

    await solicitar(dut, lectura, direccion, dato)

    comando, direccion_spi = await with_timeout(
        modelo, 100, "us"
    )

    await esperar_fin(dut)

    assert direccion_spi == direccion
    assert comando == (0x03 if lectura else 0x02)

    if lectura:
        return int(dut.rdata.value)


@cocotb.test()
async def prueba_memoria_integrada(dut):

    await inicializar(dut)

    memoria = {}

    datos = {
        0x0010: 0x12345678,
        0x0014: 0xA5C39E71,
        0x00A0: 0xFFFFFFFF
    }

    for direccion, dato in datos.items():

        await transaccion(
            dut, memoria, False, direccion, dato
        )

        dut._log.info(
            f"Escritura: 0x{direccion:04X} "
            f"-> 0x{dato:08X}"
        )

    for direccion, esperado in datos.items():

        recibido = await transaccion(
            dut, memoria, True, direccion
        )

        dut._log.info(
            f"Lectura: 0x{direccion:04X} "
            f"-> 0x{recibido:08X}"
        )

        assert recibido == esperado

    # Sobrescribir una posicion de memoria
    datos[0x0014] = 0x80000001

    await transaccion(
        dut, memoria, False,
        0x0014, datos[0x0014]
    )

    # Verificar que las demas posiciones
    # no fueron modificadas
    for direccion, esperado in datos.items():

        recibido = await transaccion(
            dut, memoria, True, direccion
        )

        assert recibido == esperado

    dut._log.info(
        "Memoria SPI verificada correctamente"
    )
