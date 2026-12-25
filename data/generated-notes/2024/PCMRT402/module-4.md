# Digital Electronics (PCMRT402) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Sequential circuits store state, so their output depends on history as well as present input. This module covers latches and flip-flops, triggering, flip-flop tables and characteristic equations, counter and shift-register design, programmable logic devices, and Verilog models of JK and D flip-flops.

## Latches, flip-flops and FSM
A **latch** is level-sensitive; it is transparent while the enable is high. A **flip-flop** is edge-triggered and samples input only at a clock edge.

**Triggering:**
- **Level triggering** - the device responds while the clock is at a level (latch).
- **Edge triggering** - the device responds only at the rising (positive) or falling (negative) edge, giving predictable timing.

A **finite state machine (FSM)** has states, inputs, outputs and next-state logic. In a **Moore** machine output depends on state only; in a **Mealy** machine output depends on state and input.

## Flip-flop types
| FF | Characteristic equation | Excitation (Q -> Q+) |
|---|---|---|
| SR | Q+ = S + R'Q (SR = 0) | 0->1: S=1; 1->0: R=1 |
| JK | Q+ = JQ' + K'Q | toggle: J=1, K=1 |
| D | Q+ = D | D = Q+ |
| T | Q+ = T XOR Q | T = Q XOR Q+ |

- **SR flip-flop:** set and reset; S = R = 1 is invalid.
- **JK flip-flop:** the invalid state becomes toggle, removing the constraint.
- **Master-slave JK (MS-JK):** two latches, master then slave, on opposite clock phases; it avoids the race-around problem of a level-triggered JK, though a narrow clock pulse can still cause it.
- **D flip-flop:** the data or delay element, the basic register cell.
- **T flip-flop:** toggles, the basic counter cell.

**Race-around condition:** in a level-triggered JK with J = K = 1 and a pulse longer than the propagation delay, the output toggles repeatedly. Edge triggering or master-slave avoids it.

## Counters
- **Asynchronous (ripple):** each FF clocks the next; simple but the cumulative delay limits speed.
- **Synchronous:** all FFs share the clock; faster and decode-free of ripple glitches.
- **MOD-N counter:** counts N states then resets. N flip-flops give up to 2^n states; a MOD-6 counter can be made by detecting 110 and clearing (or by self-starting design). A decade (MOD-10) counter is the classic BCD counter.
- **Ring counter:** a circulating single 1 through n FFs, n states (needs initialisation).
- **Johnson (twisted-ring) counter:** the complement of the last output is fed back, giving 2n states.

## Shift registers
A chain of FFs that moves data one stage per clock:
- **SISO** - serial in, serial out (delay line).
- **SIPO** - serial in, parallel out.
- **PISO** - parallel in, serial out.
- **PIPO** - parallel in, parallel out (a buffer/register).

They can also multiply or divide by 2 by shifting left or right.

## Programmable logic devices
- **PAL (Programmable Array Logic):** programmable AND array fixed to an OR array; simple and fast.
- **PLA (Programmable Logic Array):** both AND and OR arrays programmable; more flexible but slower.
- **FPGA (Field Programmable Gate Array):** configurable logic blocks, routing and I/O blocks, configured by look-up tables and interconnect; high capacity and reconfigurable, with higher cost/latency than an ASIC.

## Verilog models
```verilog
module jkff(input clk, j, k, output reg q);
  always @(posedge clk)
    case ({j,k})
      2'b00: q <= q; 2'b01: q <= 0;
      2'b10: q <= 1; 2'b11: q <= ~q;
    endcase
endmodule

module dff(input clk, d, output reg q);
  always @(posedge clk) q <= d;
endmodule
```

Use non-blocking assignments (`<=`) in clocked `always` blocks to model flip-flops correctly.

**Exam tip:** Draw the timing diagram for a master-slave JK when asked about race-around.

## Quick self-check
1. Characteristic equation of a JK flip-flop? - Q+ = JQ' + K'Q.
2. States in a 4-bit Johnson counter? - 2n = 8.
3. Why use edge triggering? - To sample once per clock period and avoid race-around.
