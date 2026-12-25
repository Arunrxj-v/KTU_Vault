# Compiler Design (CST302) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final module covers the last two phases of the compiler: optimisation, which improves intermediate code, and code generation, which translates it into target machine code. It surveys the main sources of optimisation, how optimisations are classified, and the practical issues involved in generating good machine code.

## Principal Sources of Optimization
Optimisation removes inefficiencies that naive translation introduces.
- **Redundant computation:** common subexpressions, dead code, repeated loads.
- **Loop inefficiency:** code motion of loop-invariant expressions, strength reduction (e.g. multiplication by a loop index replaced by repeated addition), induction variables.
- **Procedure calls:** inlining and eliminating unnecessary calls.
- **Address computation:** replacing expensive address expressions with pointer arithmetic.
**Exam tip:** Quote the classic example where an invariant expression is moved out of a loop and the instruction count drops.

## Machine-Dependent and Machine-Independent Optimizations
- **Machine-independent:** transformations on the IR that assume no target, e.g. constant folding, common subexpression elimination, dead-code elimination, copy propagation, loop optimisation.
- **Machine-dependent:** exploit target features, e.g. register allocation, instruction selection, peephole optimisation, addressing modes, hardware-specific strength reduction.
**Exam tip:** Be ready to classify examples as machine dependent or independent - a common short-answer item.

## Local and Global Optimizations
- **Local:** within a single basic block - local constant folding, local common subexpression elimination, dead-code elimination.
- **Global:** across basic blocks - data-flow analysis (reaching definitions, live variables), global constant propagation, loop optimisation.
- **Basic blocks and flow graphs** are the foundation: a basic block is a maximal straight-line sequence with one entry and one exit.
- All optimisations must preserve semantics: the Golden Rule is that the program must produce the same output.

## Issues in the Design of a Code Generator
A code generator must choose instructions, allocate registers and order operations.
- **Input:** an IR plus symbol table; **output:** target code.
- **Instruction selection:** matching IR patterns to target instructions.
- **Register allocation and assignment:** decide which values live in registers (graph colouring or heuristics) and spill to memory when few are available.
- **Instruction ordering:** schedule using dependencies, respecting delays and pipelines.
- It must also balance correctness, speed, code size, and target architecture features.

## Target Language
Properties of the target language shape code generation.
- Choices: absolute machine code, relocatable object code, assembly language, or virtual-machine bytecode.
- Instruction formats contain an operator, operand addresses, addressing modes, and register fields.
- Addressing modes (indexed, indirect, auto-increment) make code compact but complicate selection; RISC vs CISC instruction sets differ in regularity.

## A Simple Code Generator
A straightforward generator walks the IR and emits code using a **register descriptor** (which values are in which registers) and an **address descriptor** (where each name's value currently lives).
1. For each instruction `x = y op z`, obtain a register for x, reusing a dead one if possible.
2. Load operands not already in registers; the descriptors avoid redundant loads.
3. Emit the instruction and update both descriptors.
4. At the end of a block, store live values back to memory.
- Registers are freed when their values become dead; tailoring allocation by liveness yields better code.
- The result is correct but not optimal; peephole optimisation can improve it afterwards.
**Exam tip:** Be able to hand-simulate the simple generator on a short three-address sequence while tracking both descriptors.

## Quick self-check
1. *Give two machine-independent optimisations.* - Constant folding and common subexpression elimination.
2. *What distinguishes local from global optimisation?* - Local works within one basic block; global works across the control-flow graph using data-flow analysis.
3. *What do the register and address descriptors track?* - Which values are in each register, and where each name's current value is stored.
