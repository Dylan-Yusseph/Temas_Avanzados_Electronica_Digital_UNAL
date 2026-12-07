import cocotb
from cocotb.clock import Clock
from cocotb.triggers import (
    RisingEdge, FallingEdge, Timer, ReadOnly
)


@cocotb.test()
async def prueba_firmware_riscv(dut):

    dut.reset.value = 0

    cocotb.start_soon(
        Clock(dut.clk, 20, unit="ns").start()
    )

    for _ in range(5):
        await FallingEdge(dut.clk)

    await Timer(1, unit="ns")
    dut.reset.value = 1

    for ciclo in range(1, 5001):

        await RisingEdge(dut.clk)
        await ReadOnly()

        resultado = int(dut.status.value)

        if resultado == 0xBAD00001:
            raise AssertionError(
                "El firmware detecto un error"
            )

        if resultado == 0x600D600D:

            dut._log.info(
                "Firmware RISC-V ejecutado correctamente"
            )

            dut._log.info(
                f"Ciclos desde el reset: {ciclo}"
            )

            dut._log.info(
                "Variables y pila verificadas"
            )

            return

    raise AssertionError(
        "Tiempo de ejecucion agotado"
    )
