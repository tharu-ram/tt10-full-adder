import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer


@cocotb.test()
async def test_project(dut):

    dut._log.info("Start")

    # set clock period to 10 us (100 kHz)
    clock = Clock(dut.clk, 10, units="us")
    cocotb.start_soon(clock.start())

    # reset
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    await ClockCycles(dut.clk, 10)

    dut.rst_n.value = 1

    dut._log.info("Test full adder behavior")

    # A, B, Cin, Sum, Cout
    test_cases = [
        (0, 0, 0, 0, 0),
        (0, 0, 1, 1, 0),
        (0, 1, 0, 1, 0),
        (0, 1, 1, 0, 1),
        (1, 0, 0, 1, 0),
        (1, 0, 1, 0, 1),
        (1, 1, 0, 0, 1),
        (1, 1, 1, 1, 1)
    ]

    for A, B, Cin, Sum, Cout in test_cases:

        dut.ui_in.value = A | (B << 1) | (Cin << 2)

        await ClockCycles(dut.clk, 10)
        await Timer(1, units="ns")

        expected = Sum | (Cout << 1)

        assert int(dut.uo_out.value) == expected

        dut._log.info(
            f"A={A}, B={B}, Cin={Cin}, "
            f"Sum={Sum}, Cout={Cout}: PASS"
        )

    dut._log.info("All full adder tests passed")
