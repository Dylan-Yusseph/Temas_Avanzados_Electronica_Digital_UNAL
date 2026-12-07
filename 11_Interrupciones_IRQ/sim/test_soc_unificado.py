import cocotb

from pathlib import Path
from cocotb.clock import Clock
from cocotb.triggers import (
    RisingEdge, FallingEdge,
    ReadOnly, Timer, First
)


async def capturar(dut, cs, other, cantidad):

    valor = 0

    for _ in range(cantidad):

        await RisingEdge(dut.spi_clk)
        await ReadOnly()

        assert int(cs.value) == 0
        assert int(other.value) == 1

        valor = (
            (valor << 1) |
            int(dut.spi_mosi.value)
        )

    return valor


async def transmitir(dut, cs, other, dato):

    for bit in range(31, -1, -1):

        await FallingEdge(dut.spi_clk)

        dut.spi_miso.value = (
            (dato >> bit) & 1
        )

        await RisingEdge(dut.spi_clk)
        await ReadOnly()

        assert int(cs.value) == 0
        assert int(other.value) == 1


async def finalizar(dut, cs):

    await First(
        RisingEdge(dut.spi_clk),
        RisingEdge(cs)
    )

    await ReadOnly()

    assert int(dut.spi_clk.value) == 0

    assert int(dut.cs_flash_n.value) == 1
    assert int(dut.cs_ram_n.value) == 1


async def modelo_spi(
    dut, firmware, memoria, eventos, fetch
):

    wren = False

    while True:

        await First(
            FallingEdge(dut.cs_flash_n),
            FallingEdge(dut.cs_ram_n)
        )

        await ReadOnly()

        flash = int(dut.cs_flash_n.value) == 0
        ram = int(dut.cs_ram_n.value) == 0

        assert flash != ram
        assert int(dut.spi_clk.value) == 0

        cs = (
            dut.cs_ram_n if ram
            else dut.cs_flash_n
        )

        other = (
            dut.cs_flash_n if ram
            else dut.cs_ram_n
        )

        comando = await capturar(
            dut, cs, other, 8
        )

        if ram and comando == 0x06:

            await finalizar(dut, cs)

            wren = True

            eventos.append(("WREN",))

            dut._log.info("RAM WREN")

            continue

        direccion = await capturar(
            dut, cs, other, 24
        )

        if flash:

            assert comando == 0x03

            assert direccion % 4 == 0
            assert direccion + 4 <= len(firmware)

            datos = firmware[
                direccion:direccion + 4
            ]

            serial = int.from_bytes(
                datos, "big"
            )

            instruccion = int.from_bytes(
                datos, "little"
            )

            await transmitir(
                dut, cs, other, serial
            )

            await finalizar(dut, cs)

            fetch.append(direccion)

            dut._log.info(
                f"FLASH FETCH 0x{direccion:06X}: "
                f"0x{instruccion:08X}"
            )

        elif comando == 0x02:

            assert wren, "Escritura sin WREN"

            dato = await capturar(
                dut, cs, other, 32
            )

            await finalizar(dut, cs)

            memoria[direccion] = dato

            wren = False

            eventos.append(
                ("WRITE", direccion, dato)
            )

            dut._log.info(
                f"RAM WRITE 0x{direccion:06X}: "
                f"0x{dato:08X}"
            )

        elif comando == 0x03:

            assert direccion in memoria

            dato = memoria[direccion]

            await transmitir(
                dut, cs, other, dato
            )

            await finalizar(dut, cs)

            eventos.append(
                ("READ", direccion, dato)
            )

            dut._log.info(
                f"RAM READ 0x{direccion:06X}: "
                f"0x{dato:08X}"
            )

        else:

            raise AssertionError(
                f"Comando incorrecto: {comando:02X}"
            )


@cocotb.test()
async def prueba_soc_unificado(dut):

    firmware = Path(
        "../firmware/program.bin"
    ).read_bytes()

    memoria = {}
    eventos = []
    fetch = []

    dut.reset.value = 0
    dut.irq.value = 0
    dut.spi_miso.value = 0

    cocotb.start_soon(
        Clock(dut.clk, 20, unit="ns").start()
    )

    for _ in range(5):
        await RisingEdge(dut.clk)

    await Timer(1, unit="ns")

    cocotb.start_soon(
        modelo_spi(
            dut, firmware, memoria,
            eventos, fetch
        )
    )

    dut.reset.value = 1

    for ciclo in range(100000):

        await RisingEdge(dut.clk)
        await ReadOnly()

        assert not (
            int(dut.cs_flash_n.value) == 0
            and int(dut.cs_ram_n.value) == 0
        )

        estado = int(dut.status.value)

        if estado == 0xBAD00001:

            raise AssertionError(
                "El firmware detecto un error"
            )

        if estado == 0x600D600D:

            assert fetch[:3] == [0, 4, 8]

            assert eventos == [
                ("WREN",),
                ("WRITE", 0x10, 0xA5C39E71),
                ("WREN",),
                ("WRITE", 0x14, 0x80000001),
                ("READ", 0x10, 0xA5C39E71),
                ("READ", 0x14, 0x80000001)
            ], eventos

            assert memoria[0x10] == 0xA5C39E71
            assert memoria[0x14] == 0x80000001

            dut._log.info(
                "STATUS CORRECTO: 0x600D600D"
            )

            dut._log.info(
                f"Instrucciones desde Flash: "
                f"{len(fetch)}"
            )

            dut._log.info(
                f"Ciclos empleados: {ciclo + 1}"
            )

            dut._log.info(
                "FLASH, RAM SPI, PILA Y VARIABLES OK"
            )

            return

    raise AssertionError(
        "Tiempo de simulacion agotado"
    )
