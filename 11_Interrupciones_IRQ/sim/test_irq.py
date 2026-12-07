import cocotb

from pathlib import Path
from cocotb.clock import Clock
from cocotb.triggers import (
    RisingEdge, FallingEdge,
    ReadOnly, Timer
)

from test_soc_unificado import modelo_spi


async def generar_irq(dut):

    # Esperar el inicio de una
    # transferencia hacia SPI RAM.

    await FallingEdge(dut.cs_ram_n)

    await FallingEdge(dut.clk)
    await Timer(1, unit="ns")

    dut.irq.value = 1

    dut._log.info(
        "IRQ EXTERNA DURANTE TRANSFERENCIA RAM"
    )

    for _ in range(4):
        await FallingEdge(dut.clk)

    await Timer(1, unit="ns")

    dut.irq.value = 0


@cocotb.test()
async def prueba_interrupcion(dut):

    firmware = Path(
        "../firmware/program_irq.bin"
    ).read_bytes()

    simbolos = {}

    for linea in Path(
        "../firmware/program_irq.sym"
    ).read_text().splitlines():

        campos = linea.split()

        if len(campos) == 3:
            simbolos[campos[2]] = int(
                campos[0], 16
            )

    retorno = simbolos["resume"]
    handler = simbolos["handler"]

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
            dut, firmware,
            memoria, eventos, fetch
        )
    )

    tarea_irq = cocotb.start_soon(
        generar_irq(dut)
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
                "El firmware detecto un error IRQ"
            )

        if estado == 0x600D600D:

            await tarea_irq

            assert fetch.count(handler) == 1

            i = fetch.index(handler)

            assert i > 0

            assert fetch[i-1:i+4] == [
                retorno - 4,
                handler,
                handler + 4,
                handler + 8,
                retorno
            ], fetch

            assert eventos == [
                ("WREN",),
                ("WRITE", 0x10, 0xA5C39E71),
                ("READ", 0x10, 0xA5C39E71)
            ], eventos

            assert memoria[0x10] == 0xA5C39E71

            dut._log.info(
                f"MTVEC: 0x{handler:08X}"
            )

            dut._log.info(
                f"MEPC: 0x{retorno:08X}"
            )

            dut._log.info(
                "RUTINA IRQ EJECUTADA UNA VEZ"
            )

            dut._log.info(
                "MRET Y RETORNO CORRECTOS"
            )

            dut._log.info(
                "TRANSFERENCIA SPI RAM CONSERVADA"
            )

            dut._log.info(
                f"Ciclos empleados: {ciclo+1}"
            )

            dut._log.info(
                "STATUS CORRECTO: 0x600D600D"
            )

            return

    raise AssertionError(
        "Tiempo de simulacion agotado"
    )
