## How it works

This combinational circuit implements F = AB + C'.
The output F is high when A and B are both high, or when C is low.
A second output, C_N, provides the complement of C.

The inputs and outputs use the following Tiny Tapeout pins.

| Signal | Tiny Tapeout pin | Function |
|--------|-----------------|----------|
| A | ui_in[0] | First AND input |
| B | ui_in[1] | Second AND input |
| C | ui_in[2] | Input to the inverter |
| F | uo_out[0] | Result of AB + C' |
| C_N | uo_out[1] | Complement of C |

The circuit has no stored state. Clock and reset are unused.
Unused output bits are driven low, and the bidirectional
output enables are held low.

## How to test

Apply all eight combinations of A, B, and C.
Compare F and C_N with the truth table below.

| A | B | C | F | C_N |
|---|---|---|---|-----|
| 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

The cocotb test applies each combination for 100 ns.
It checks both outputs against the expected values and
checks that all unused output bits remain low.
The complete test lasts 800 ns.

## External hardware

None is required for simulation.
