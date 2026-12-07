import cocotb

from cocotb.clock import Clock
from cocotb.triggers import (
    RisingEdge, FallingEdge,
    ReadOnly, Timer, First, with_timeout
)


async def capturar(dut, cs, other_cs, cantidad):

    valor = 0

    for _ in range(cantidad):

        await RisingEdge(dut.CLK)
        await ReadOnly()

        assert int(cs.value) == 0
        assert int(other_cs.value) == 1

        valor = (
            (valor << 1) |
            int(dut.MOSI.value)
        )

    return valor


async def terminar_trama(dut, cs):

    await First(
        RisingEdge(dut.CLK),
        RisingEdge(cs)
    )

    await ReadOnly()

    assert int(cs.value) == 1
    assert int(dut.CLK.value) == 0

    assert int(dut.CS_FLASH_N.value) == 1
    assert int(dut.CS_RAM_N.value) == 1


async def modelo_memoria(
    dut, ram, wr, address, data, memory
):

    cs = dut.CS_RAM_N if ram else dut.CS_FLASH_N

    other_cs = (
        dut.CS_FLASH_N if ram
        else dut.CS_RAM_N
    )

    await FallingEdge(cs)

    # Habilitacion de escritura WREN.
    if ram and wr:

        comando = await capturar(
            dut, cs, other_cs, 8
        )

        assert comando == 0x06

        await terminar_trama(dut, cs)

        assert int(dut.busy.value) == 1

        dut._log.info("RAM WREN: 8 pulsos")

        await FallingEdge(cs)

    encabezado = await capturar(
        dut, cs, other_cs, 32
    )

    comando = encabezado >> 24
    direccion = encabezado & 0xFFFFFF

    assert direccion == address

    assert comando == (0x02 if wr else 0x03)

    if wr:

        recibido = await capturar(
            dut, cs, other_cs, 32
        )

        assert recibido == data

        memory[direccion] = recibido

    else:

        if ram:
            palabra = memory[direccion]
        else:
            palabra = data

        serial = palabra

        if not ram:

            serial = int.from_bytes(
                palabra.to_bytes(4, "little"),
                "big"
            )

        for bit in range(31, -1, -1):

            await FallingEdge(dut.CLK)

            dut.MISO.value = (
                (serial >> bit) & 1
            )

            await RisingEdge(dut.CLK)
            await ReadOnly()

            assert int(cs.value) == 0
            assert int(other_cs.value) == 1

    await terminar_trama(dut, cs)

    dispositivo = "RAM" if ram else "FLASH"
    operacion = "WRITE" if wr else "READ"

    dut._log.info(
        f"{dispositivo} {operacion} "
        f"0x{direccion:06X}: "
        f"0x{data:08X}, 64 pulsos"
    )


async def operacion(
    dut, ram, wr, address, data, memory
):

    await FallingEdge(dut.clk)
    await Timer(1, unit="ns")

    modelo = cocotb.start_soon(
        modelo_memoria(
            dut, ram, wr,
            address, data, memory
        )
    )

    dut.select_ram.value = ram
    dut.wr.value = wr
    dut.address.value = address
    dut.wdata.value = data

    dut.req.value = 1

    await RisingEdge(dut.clk)
    await ReadOnly()

    assert int(dut.busy.value) == 1

    await FallingEdge(dut.clk)

    dut.req.value = 0

    await with_timeout(modelo, 40, "us")

    await RisingEdge(dut.clk)
    await ReadOnly()

    assert int(dut.busy.value) == 0

    if not wr:

        assert int(dut.rdata.value) == data, (
            f"Esperado: 0x{data:08X}, "
            f"recibido: 0x{int(dut.rdata.value):08X}"
        )


@cocotb.test()
async def prueba_bus_compartido(dut):

    memory = {}

    dut.reset.value = 0
    dut.req.value = 0
    dut.select_ram.value = 0
    dut.wr.value = 0
    dut.address.value = 0
    dut.wdata.value = 0
    dut.MISO.value = 0

    cocotb.start_soon(
        Clock(dut.clk, 20, unit="ns").start()
    )

    for _ in range(5):
        await RisingEdge(dut.clk)

    await Timer(1, unit="ns")

    dut.reset.value = 1

    # Leer instruccion desde Flash.
    await operacion(
        dut, 0, 0, 0x000000,
        0x02500293, memory
    )

    # Escribir dato en RAM.
    await operacion(
        dut, 1, 1, 0x000010,
        0xA5C39E71, memory
    )

    # Leer otra instruccion desde Flash.
    await operacion(
        dut, 0, 0, 0x000004,
        0x00500313, memory
    )

    # Recuperar el dato almacenado en RAM.
    await operacion(
        dut, 1, 0, 0x000010,
        0xA5C39E71, memory
    )

    # Regresar nuevamente a Flash.
    await operacion(
        dut, 0, 0, 0x000008,
        0x006283B3, memory
    )

    assert memory[0x10] == 0xA5C39E71

    dut._log.info(
        "BUS SPI COMPARTIDO: "
        "5 OPERACIONES EXITOSAS"
    )
