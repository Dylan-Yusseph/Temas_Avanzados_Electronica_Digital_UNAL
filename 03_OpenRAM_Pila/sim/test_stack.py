import cocotb
from cocotb.triggers import Timer

BASE = 0x00030000
TOP = BASE + 128


async def inicializar(dut):
    dut.clk.value = 0
    dut.en.value = 0
    dut.addr.value = BASE
    dut.wdata.value = 0
    dut.wmask.value = 0
    await Timer(10, unit="ns")


async def acceso(dut, direccion, dato=0, mascara=0):
    dut.en.value = 1
    dut.addr.value = direccion
    dut.wdata.value = dato
    dut.wmask.value = mascara

    await Timer(5, unit="ns")

    dut.clk.value = 1
    await Timer(10, unit="ns")

    dut.clk.value = 0
    await Timer(10, unit="ns")


async def escribir(dut, direccion, dato, mascara=15):
    await acceso(dut, direccion, dato, mascara)


async def leer(dut, direccion):
    await acceso(dut, direccion)
    return int(dut.rdata.value)


@cocotb.test()
async def prueba_lectura_escritura(dut):
    await inicializar(dut)

    dato = 0x12345678

    await escribir(dut, BASE, dato)
    recibido = await leer(dut, BASE)

    dut._log.info(f"Esperado: 0x{dato:08X}")
    dut._log.info(f"Recibido: 0x{recibido:08X}")

    assert recibido == dato


@cocotb.test()
async def prueba_pila_lifo(dut):
    await inicializar(dut)

    sp = TOP
    datos = [0x11111111, 0x22222222, 0x33333333]

    # PUSH: almacenar datos en la pila
    for dato in datos:
        sp -= 4
        await escribir(dut, sp, dato)

        dut._log.info(
            f"PUSH 0x{dato:08X} SP=0x{sp:08X}"
        )

    # POP: recuperar en orden inverso
    for esperado in reversed(datos):
        recibido = await leer(dut, sp)

        dut._log.info(
            f"POP 0x{recibido:08X} SP=0x{sp:08X}"
        )

        assert recibido == esperado

        sp += 4

    assert sp == TOP


@cocotb.test()
async def prueba_escritura_por_byte(dut):
    await inicializar(dut)

    await escribir(dut, BASE, 0x11223344)

    await escribir(
        dut, BASE, 0xAABBCCDD, 0b0101
    )

    recibido = await leer(dut, BASE)

    dut._log.info(f"Resultado: 0x{recibido:08X}")

    assert recibido == 0x11BB33DD


@cocotb.test()
async def prueba_limites(dut):
    await inicializar(dut)

    await escribir(dut, BASE, 0x12345678)
    await escribir(dut, TOP - 4, 0xFFFFFFFF)

    assert await leer(dut, BASE) == 0x12345678
    assert await leer(dut, TOP - 4) == 0xFFFFFFFF

    # Intento de acceso fuera de la memoria
    await escribir(dut, TOP, 0xAAAAAAAA)

    assert int(dut.hit.value) == 0

    # El acceso invalido no debe modificar la RAM
    assert await leer(dut, BASE) == 0x12345678

    dut._log.info("Limites verificados")
