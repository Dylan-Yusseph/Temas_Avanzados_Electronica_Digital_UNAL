import cocotb

from pathlib import Path
from cocotb.clock import Clock
from cocotb.triggers import (
    RisingEdge, ReadOnly, Timer
)

from test_soc_unificado import modelo_spi


@cocotb.test()
async def prueba_banco_registros(dut):

    firmware = Path(
        "../firmware/program_regfile.bin"
    ).read_bytes()

    memoria = {}
    eventos = []
    fetch = []

    esperados = {0: 0}

    for i in range(1, 31):
        esperados[4*i] = 256+i

    esperados[124] = 0x00010000

    esperados.update({
        128: 0x00000203,
        132: 0x00001010,
        136: 0x00000101,
        140: 0xF8000000,
        144: 0x00000808,
        148: 0x00000101,
        152: 0xF0000000,
        156: 0x00000101,
        160: 0x00000101,
        164: 0x00000101,
        168: 0x00000101
    })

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

    dut.reset.value = 1

    for ciclo in range(250000):

        await RisingEdge(dut.clk)
        await ReadOnly()

        assert not (
            int(dut.cs_flash_n.value) == 0
            and int(dut.cs_ram_n.value) == 0
        )

        if int(dut.status.value) == 0x600D600D:

            assert len(memoria) == 43

            for direccion, esperado in esperados.items():

                recibido = memoria.get(direccion)

                assert recibido == esperado, (
                    f"Direccion 0x{direccion:04X}: "
                    f"esperado 0x{esperado:08X}, "
                    f"recibido {recibido}"
                )

                if direccion < 128:

                    dut._log.info(
                        f"x{direccion//4:02d}: "
                        f"0x{recibido:08X} PASS"
                    )

                else:

                    dut._log.info(
                        f"ALU 0x{direccion:04X}: "
                        f"0x{recibido:08X} PASS"
                    )

            eventos_esperados = []

            for direccion, dato in esperados.items():

                eventos_esperados.extend([
                    ("WREN",),
                    ("WRITE", direccion, dato)
                ])

            assert eventos == eventos_esperados

            dut._log.info(
                "REGISTROS VERIFICADOS: 32/32"
            )

            dut._log.info(
                "OPERACIONES ADICIONALES: 11/11"
            )

            dut._log.info("PROTECCION X0: PASS")

            dut._log.info(
                "DESPLAZAMIENTOS ALU: PASS"
            )

            dut._log.info(
                f"Instrucciones desde Flash: "
                f"{len(fetch)}"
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
