import cocotb

from cocotb.clock import Clock
from cocotb.triggers import (
    RisingEdge, FallingEdge,
    ReadOnly, Timer, First, with_timeout
)


async def inicializar(dut):

    dut.reset.value = 0
    dut.rstrb.value = 0
    dut.word_address.value = 0
    dut.MISO.value = 0

    cocotb.start_soon(
        Clock(dut.clk, 20, unit="ns").start()
    )

    for _ in range(5):
        await RisingEdge(dut.clk)

    await Timer(1, unit="ns")


async def capturar_bits(dut, cantidad):

    resultado = 0

    for _ in range(cantidad):

        await RisingEdge(dut.CLK)
        await ReadOnly()

        assert int(dut.CS_N.value) == 0

        resultado = (
            (resultado << 1) |
            int(dut.MOSI.value)
        )

    return resultado


async def modelo_flash(dut, direccion, palabra):

    await FallingEdge(dut.CS_N)
    await ReadOnly()

    assert int(dut.CLK.value) == 0

    encabezado = await capturar_bits(dut, 32)

    comando = encabezado >> 24
    direccion_spi = encabezado & 0xFFFFFF

    assert comando == 0x03, (
        f"Comando incorrecto: {comando:02X}"
    )

    assert direccion_spi == direccion * 4, (
        f"Direccion incorrecta: {direccion_spi:06X}"
    )

    # La memoria transmite primero el byte menos
    # significativo de la palabra RISC-V.

    serial = int.from_bytes(
        palabra.to_bytes(4, "little"),
        "big"
    )

    for bit in range(31, -1, -1):

        await FallingEdge(dut.CLK)

        dut.MISO.value = (serial >> bit) & 1

        await RisingEdge(dut.CLK)
        await ReadOnly()

        assert int(dut.CS_N.value) == 0

    # Despues de 64 pulsos debe terminar
    # la transaccion, sin pulsos adicionales.

    await First(
        RisingEdge(dut.CLK),
        RisingEdge(dut.CS_N)
    )

    await ReadOnly()

    assert int(dut.CS_N.value) == 1, (
        "Se detectaron pulsos SPI adicionales"
    )

    assert int(dut.CLK.value) == 0

    dut._log.info(
        f"FLASH READ 0x{direccion_spi:06X}: "
        f"0x{palabra:08X}, 64 pulsos"
    )


async def leer_palabra(dut, direccion, palabra):

    modelo = cocotb.start_soon(
        modelo_flash(dut, direccion, palabra)
    )

    dut.word_address.value = direccion
    dut.rstrb.value = 1

    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    dut.rstrb.value = 0

    assert int(dut.rbusy.value) == 1, (
        "El controlador no acepto la solicitud"
    )

    await with_timeout(modelo, 30, "us")

    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    recibido = int(dut.rdata.value)

    assert recibido == palabra, (
        f"Esperado: 0x{palabra:08X}, "
        f"recibido: 0x{recibido:08X}"
    )

    assert int(dut.rbusy.value) == 0


@cocotb.test()
async def prueba_lectura(dut):

    await inicializar(dut)

    dut.reset.value = 1

    for _ in range(3):
        await RisingEdge(dut.clk)

    await Timer(1, unit="ns")

    await leer_palabra(dut, 0, 0x12345678)


@cocotb.test()
async def prueba_lecturas_consecutivas(dut):

    await inicializar(dut)

    dut.reset.value = 1

    for _ in range(3):
        await RisingEdge(dut.clk)

    await Timer(1, unit="ns")

    casos = [
        (0x00000, 0x00000013),
        (0x00001, 0xA5C39E71),
        (0x00002, 0xFFFFFFFF),
        (0x00003, 0x00000000),
        (0xFFFFF, 0x80000001)
    ]

    for direccion, palabra in casos:

        await leer_palabra(
            dut, direccion, palabra
        )


@cocotb.test()
async def prueba_primera_solicitud_reset(dut):

    await inicializar(dut)

    dut.reset.value = 1

    # Solicitud inmediata despues del reset.
    await leer_palabra(dut, 0, 0x00000013)

