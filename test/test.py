import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_simple_circuit(dut):
    dut.ena.value = 1
    dut.clk.value = 0
    dut.rst_n.value = 1
    dut.uio_in.value = 0

    # Each row contains A, B, C, expected F, and expected C'.
    test_vectors = [
        (0, 0, 0, 1, 1),
        (0, 0, 1, 0, 0),
        (0, 1, 0, 1, 1),
        (0, 1, 1, 0, 0),
        (1, 0, 0, 1, 1),
        (1, 0, 1, 0, 0),
        (1, 1, 0, 1, 1),
        (1, 1, 1, 1, 0),
    ]

    for a, b, c, expected_f, expected_c_n in test_vectors:
        dut.ui_in.value = a | (b << 1) | (c << 2)
        await Timer(100, unit="ns")

        expected = expected_f | (expected_c_n << 1)
        actual = int(dut.uo_out.value)

        assert actual == expected, (
            f"A={a}, B={b}, C={c}: "
            f"expected {expected:08b}, got {actual:08b}"
        )
        assert int(dut.uio_out.value) == 0
        assert int(dut.uio_oe.value) == 0

        dut._log.info(
            f"PASS: A={a}, B={b}, C={c}, "
            f"F={actual & 1}, C_N={(actual >> 1) & 1}"
        )
