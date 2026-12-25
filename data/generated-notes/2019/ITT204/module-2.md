# Computer Organization (ITT204) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module turns the instruction set into working hardware: a single-cycle datapath and control, then a pipelined version with hazard handling. Performance analysis ties the designs together with the classic CPU-time equation.

## Performance analysis
Execution time = instruction count × cycles per instruction (CPI) × clock period, or IC × CPI / clock frequency.

Speedup compares two machines: `Speedup = T_old / T_new`. For pipelines, the ideal speedup approaches the number of stages, limited by hazards, fills and drains, and unequal stage delays. Amdahl's law caps gains when only part of the work is improved.

**Exam tip:** when comparing single-cycle and pipelined CPUs, use the same program and count both cycles and clock period - a pipeline has a faster clock but more cycles.

## Single-cycle processor
All instructions complete in one clock cycle, so the clock period equals the slowest instruction path (usually load).

- **Datapath:** PC → instruction memory → register file → ALU → data memory → write back, with multiplexers selecting sources.
- **Control:** combinational logic decodes the opcode into signals (RegWrite, ALUSrc, MemRead, MemWrite, Branch, ALUOp, MemToReg).

Simple and easy to reason about, but wasteful: every instruction takes as long as the slowest, and no hardware is reused across cycles.

## Pipelined processor
Split execution into stages - e.g. IF, ID, EX, MEM, WB - so several instructions overlap. The datapath stores intermediate values in pipeline registers between stages, and control signals travel with the instruction.

Ideal speedup = number of stages; real speedup is less because of hazards and because the clock period is set by the slowest stage.

## Hazards and their solutions
- **Structural hazards** - two instructions need the same hardware. Solution: separate instruction/data memories, register-file write/read in different halves of the cycle.
- **Data hazards** - an instruction needs a result not yet written back (RAW). Solutions: forwarding/bypassing from EX/MEM or MEM/WB; load-use stall (one bubble) when forwarding cannot help; register renaming or compiler scheduling reorders instructions.
- **Control hazards** - the next PC depends on a branch. Solutions: stall until resolved, branch prediction (static or dynamic), delayed branch slots, or speculative execution.

Tiny example: `add x1, x2, x3` followed by `sub x4, x1, x5` needs the add result; forwarding from EX/MEM to the sub's EX stage avoids a stall. A load followed immediately by a dependent use still needs one bubble.

**Exam tip:** draw the pipeline diagram (instruction rows vs cycle columns) and mark the exact cycle where forwarding or a stall is needed.

## Performance analysis of the pipeline
CPI = 1 + stall cycles per instruction (ideal CPI 1 for a scalar pipeline). Total cycles = (instructions + pipeline depth − 1) + stalls. Speedup = (IC × CPI_single × T_single) / (IC × CPI_pipe × T_pipe). Reducing stalls - through better prediction or scheduling - directly improves throughput, while deeper pipelines reduce the clock period at the cost of more hazard penalty.

## Quick self-check
1. What is a RAW hazard? A later instruction reads a register before an earlier one writes it.
2. How many bubbles are needed for a load followed by a dependent ALU instruction with forwarding? One.
3. What limits ideal pipeline speedup? Hazards, pipeline fill/drain and the slowest stage determining the clock period.
