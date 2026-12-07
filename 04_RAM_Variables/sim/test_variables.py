import cocotb
from cocotb.triggers import Timer

BASE = 0x00020000
SIZE = 64
TOP = BASE + SIZE


async def inicializar(dut):
    dut.clk.value = 0
    dut.en.value = 0
    dut.addr.value = BASE
    dut.wdata.value = 0
    dut.wmask.value = 0
    await Timer(10, unit="ns")


async def acceso(dut, direccion, dato=0,
                 mascara=0, habilitado=1):

    dut.en.value = habilitado
    dut.addr.value = direccion
    dut.wdata.value = dato
    dut.wmask.value = mascara

    await Timer(5, unit="ns")

    dut.clk.value = 1
    await Timer(10, unit="ns")

    dut.clk.value = 0
    await Timer(10, unit="ns")


async def escribir(dut, direccion, dato,
                   mascara=15):
    await acceso(dut, direccion, dato, mascara)


async def leer(dut, direccion):
    await acceso(dut, direccion)
    return int(dut.rdata.value)


@cocotb.test()
async def prueba_variables_independientes(dut):

    await inicializar(dut)

    variables = {
        BASE: 25,
        BASE + 4: 100,
        BASE + 8: 2026,
        BASE + 12: 0xDEADBEEF
    }

    for direccion, dato in variables.items():
        await escribir(dut, direccion, dato)

    for direccion, esperado in variables.items():
        recibido = await leer(dut, direccion)

        dut._log.info(
            f"Variable 0x{direccion:08X}: "
            f"0x{recibido:08X}"
        )

        assert recibido == esperado


@cocotb.test()
async def prueba_actualizacion_variable(dut):

    await inicializar(dut)

    await escribir(dut, BASE, 25)
    await escribir(dut, BASE + 4, 100)

    valor = await leer(dut, BASE)

    await escribir(dut, BASE, valor + 75)

    assert await leer(dut, BASE) == 100
    assert await leer(dut, BASE + 4) == 100

    dut._log.info("Variable actualizada correctamente")


@cocotb.test()
async def prueba_escritura_por_byte(dut):

    await inicializar(dut)

    await escribir(dut, BASE, 0x11223344)

    await escribir(
        dut, BASE, 0xAABBCCDD, 0b1010
    )

    recibido = await leer(dut, BASE)

    dut._log.info(
        f"Resultado parcial: 0x{recibido:08X}"
    )

    assert recibido == 0xAA22CC44


@cocotb.test()
async def prueba_capacidad_memoria(dut):

    await inicializar(dut)

    for i in range(16):
        await escribir(dut, BASE + 4*i, i + 1000)

    for i in range(16):
        recibido = await leer(dut, BASE + 4*i)
        assert recibido == i + 1000

    dut._log.info("16 palabras verificadas")


@cocotb.test()
async def prueba_limites_y_habilitacion(dut):

    await inicializar(dut)

    await escribir(dut, BASE, 0x12345678)

    # Escritura fuera de la region
    await escribir(dut, TOP, 0xFFFFFFFF)
    assert int(dut.hit.value) == 0

    # Escritura con memoria deshabilitada
    await acceso(
        dut, BASE, 0xAAAAAAAA, 15, 0
    )

    assert await leer(dut, BASE) == 0x12345678

    dut._log.info(
        "Limites y habilitacion verificados"
    )
