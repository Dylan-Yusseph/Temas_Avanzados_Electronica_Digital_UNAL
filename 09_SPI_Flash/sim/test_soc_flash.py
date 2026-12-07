import cocotb

from pathlib import Path
from cocotb.clock import Clock
from cocotb.triggers import (
    RisingEdge, FallingEdge,
    ReadOnly, Timer, First
)


async def memoria_flash(dut, firmware, lecturas):

    while True:

        await FallingEdge(dut.flash_cs_n)
        await ReadOnly()

        assert int(dut.flash_clk.value) == 0

        encabezado = 0

        for _ in range(32):

            await RisingEdge(dut.flash_clk)
            await ReadOnly()

            assert int(dut.flash_cs_n.value) == 0

            encabezado = (
                (encabezado << 1) |
                int(dut.flash_mosi.value)
            )

        comando = encabezado >> 24
        direccion = encabezado & 0xFFFFFF

        assert comando == 0x03

        assert direccion % 4 == 0
        assert direccion + 4 <= len(firmware)

        datos = firmware[direccion:direccion+4]

        serial = int.from_bytes(datos, "big")

        instruccion = int.from_bytes(
            datos, "little"
        )

        for bit in range(31, -1, -1):

            await FallingEdge(dut.flash_clk)

            dut.flash_miso.value = (
                (serial >> bit) & 1
            )

            await RisingEdge(dut.flash_clk)
            await ReadOnly()

            assert int(dut.flash_cs_n.value) == 0

        await First(
            RisingEdge(dut.flash_clk),
            RisingEdge(dut.flash_cs_n)
        )

        await ReadOnly()

        assert int(dut.flash_cs_n.value) == 1
        assert int(dut.flash_clk.value) == 0

        lecturas.append(direccion)

        dut._log.info(
            f"FETCH 0x{direccion:06X}: "
            f"0x{instruccion:08X}"
        )


@cocotb.test()
async def ejecucion_desde_flash(dut):

    firmware = Path(
        "../firmware/program.bin"
    ).read_bytes()

    lecturas = []

    dut.reset.value = 0
    dut.flash_miso.value = 0

    cocotb.start_soon(
        Clock(dut.clk, 20, unit="ns").start()
    )

    cocotb.start_soon(
        memoria_flash(dut, firmware, lecturas)
    )

    for _ in range(5):
        await RisingEdge(dut.clk)

    await Timer(1, unit="ns")

    dut.reset.value = 1

    for ciclo in range(20000):

        await RisingEdge(dut.clk)
        await ReadOnly()

        resultado = int(dut.status.value)

        if resultado != 0:

            assert resultado == 42, (
                f"Resultado incorrecto: {resultado}"
            )

            assert lecturas[:5] == [
                0, 4, 8, 12, 16
            ], (
                f"Secuencia incorrecta: {lecturas}"
            )

            dut._log.info(
                f"RESULTADO CORRECTO: {resultado}"
            )

            dut._log.info(
                f"Ciclos empleados: {ciclo+1}"
            )

            dut._log.info(
                "Firmware ejecutado desde SPI Flash"
            )

            return

    assert False, (
        "El procesador no termino el programa"
    )
