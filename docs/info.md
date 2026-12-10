## How it works

A full adder is a combinational logic circuit that
adds two binary inputs and a carry input to produce
a sum output and a carry output.

The design is implemented using XOR, AND, and OR
logic operations.

Sum = A XOR B XOR Cin

Cout = (A AND B) OR (Cin AND (A XOR B))

## How to test

Apply all possible input combinations and verify
that the outputs match the expected values in
the following truth table.

| A | B | Cin | Sum | Cout |
|---|---|-----|-----|------|
| 0 | 0 | 0   | 0   | 0    |
| 0 | 0 | 1   | 1   | 0    |
| 0 | 1 | 0   | 1   | 0    |
| 0 | 1 | 1   | 0   | 1    |
| 1 | 0 | 0   | 1   | 0    |
| 1 | 0 | 1   | 0   | 1    |
| 1 | 1 | 0   | 0   | 1    |
| 1 | 1 | 1   | 1   | 1    |

## External hardware

NONE

## Pinout

### Inputs

| Pin   | Name |
|-------|------|
| ui[0] | A    |
| ui[1] | B    |
| ui[2] | Cin  |
| ui[3] |      |
| ui[4] |      |
| ui[5] |      |
| ui[6] |      |
| ui[7] |      |

### Outputs

| Pin   | Name |
|-------|------|
| uo[0] | Sum  |
| uo[1] | Cout |
| uo[2] |      |
| uo[3] |      |
| uo[4] |      |
| uo[5] |      |
| uo[6] |      |
| uo[7] |      |
