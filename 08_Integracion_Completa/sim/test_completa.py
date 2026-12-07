import cocotb

from cocotb.clock import Clock
from cocotb.triggers import (
    RisingEdge, FallingEdge,
    ReadOnly, Timer, with_timeout
)


async def capturar_bits(dut, cantidad):

    dato = 0

    for _ in range(cantidad):

        await RisingEdge(dut.spi_clk)
        await ReadOnly()

        assert int(dut.spi_cs_n.value) == 0

        dato = (
            (dato << 1) |
            int(dut.spi_mosi.value)
        )

    return dato


async def modelo_spi(dut, memoria):

    operaciones = [
        (0x02, 0x0010, 0x12345678),
        (0x02, 0x0014, 0xA5C39E71),
        (0x03, 0x0010, 0x12345678),
        (0x03, 0x0014, 0xA5C39E71),
        (0x02, 0x0014, 0x80000001),
        (0x03, 0x0014, 0x80000001),
        (0x03, 0x0010, 0x12345678)
    ]

    for cmd_esp, dir_esp, dato_esp in operaciones:

        await FallingEdge(dut.spi_cs_n)
        await ReadOnly()

        assert int(dut.spi_clk.value) == 0

        encabezado = await capturar_bits(dut, 32)

        comando = encabezado >> 24
        direccion = encabezado & 0xFFFFFF

        assert comando == cmd_esp
        assert direccion == dir_esp

        if comando == 0x02:

            dato = await capturar_bits(dut, 32)

            assert dato == dato_esp

            for i in range(4):
                memoria[direccion + i] = (
                    dato >> (24 - 8*i)
                ) & 0xFF

            dut._log.info(
                f"SPI WRITE 0x{direccion:04X}: "
                f"0x{dato:08X}"
            )

        elif comando == 0x03:

            dato = 0

            for i in range(4):
                dato = (
                    (dato << 8) |
                    memoria[direccion + i]
                )

            assert dato == dato_esp

            for bit in range(31, -1, -1):

                await FallingEdge(dut.spi_clk)

                dut.spi_miso.value = (
                    dato >> bit
                ) & 1

                await RisingEdge(dut.spi_clk)
                await ReadOnly()

                assert int(dut.spi_cs_n.value) == 0

            dut._log.info(
                f"SPI READ 0x{direccion:04X}: "
                f"0x{dato:08X}"
            )

        await FallingEdge(dut.spi_clk)
        await ReadOnly()

        assert int(dut.spi_cs_n.value) == 1

    dut._log.info("7 transacciones SPI verificadas")


@cocotb.test()
async def prueba_integracion_completa(dut):

    dut.reset.value = 0
    dut.spi_miso.value = 0

    cocotb.start_soon(
        Clock(dut.clk, 20, unit="ns").start()
    )

    for _ in range(5):
        await FallingEdge(dut.clk)

    await Timer(1, unit="ns")

    memoria = {}

    modelo = cocotb.start_soon(
        modelo_spi(dut, memoria)
    )

    dut.reset.value = 1

    for ciclo in range(20000):

        await RisingEdge(dut.clk)
        await ReadOnly()

        estado = int(dut.status.value)

        if estado == 0xBAD00001:

            raise AssertionError(
                "El firmware detecto un error"
            )

        if estado == 0x600D600D:

            await with_timeout(modelo, 10, "us")

            dut._log.info(
                "Pila, variables y SPIRAM verificadas"
            )

            dut._log.info(
                f"Ciclos desde el reset: {ciclo + 1}"
            )

            return

    raise AssertionError(
        "Tiempo de simulacion agotado"
    )
