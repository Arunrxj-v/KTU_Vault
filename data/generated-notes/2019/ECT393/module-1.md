# FPGA BASED SYSTEM DESIGN (ECT393) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces Verilog HDL as the design entry for FPGA systems: lexical conventions, modules and ports, operators, gate-level modelling, system tasks and compiler directives, test benches, data-flow and behavioural modelling, and tasks/functions.

## Verilog HDL Coding Style: Lexical Conventions
- Case-sensitive identifiers; keywords are lowercase; comments are // single-line or /* multi-line */.
- Numbers: &lt;size&gt;'&lt;base&gt;&lt;value&gt;, e.g. 4'b1010, 8'hFF, 16'd255; unsized numbers default to 32 bits.
- Whitespace is insignificant; statements end with a semicolon; a file can contain many modules.
- Good style: one module per file, meaningful names, consistent indentation and comments.

## Ports and Modules
- A module is the basic design unit: `module name (port list); ... endmodule`.
- Port directions: input, output, inout (bidirectional).
- Ports can be declared ANSI-style in the header or in the module body.
- Instantiation connects a module into a parent: `adder u1 (.a(a), .b(b), .sum(sum));` (named) or positional `adder u1 (a, b, sum);`.
- Top-level modules have no ports; leaf modules implement the logic.

## Operators
- Arithmetic: + − * / %; relational: < <= > >=; equality: == != (logical), === !== (case equality).
- Logical: && || !; bitwise: ~ & | ^ ~^.
- Reduction: & | ^ ~& over all bits of a vector.
- Shift: << >>; concatenation {a,b}; replication {n{a}}; conditional ?:.
- **Exam tip:** know the difference between bitwise (&) and logical (&&), and between == and ===.

## Gate Level Modeling
- Built-in primitives: and, or, nand, nor, xor, xnor, not, buf, with optional instance names and delays.
- Example: `and g1 (y, a, b);` means y = a AND b; `not g2 (n, a);`.
- Structural models wire primitives together - the lowest abstraction level.
- Not synthesizable issues: primitives with ambiguous drive strengths rarely matter in exams, but know the standard ones.

## System Tasks and Compiler Directives
- System tasks start with $: $display, $write, $monitor (continuous watch), $stop, $finish, $time, $random, $dumpfile/$dumpvars for waveforms.
- Compiler directives start with a backtick: `timescale 1ns/1ps, `define WIDTH 8, `include "file.v", `ifdef/`else/`endif.
- `timescale defines the time unit and precision for delays.

## Test Bench
- A test bench is a top-level module without ports that instantiates the design under test (DUT) and applies stimulus.
- Stimulus is generated with initial blocks (fixed sequences) or always blocks (periodic clocks, e.g. `always #5 clk = ~clk;`).
- Self-checking benches compare DUT outputs against expected values and report with $display/$error.
- **Exam tip:** write a complete test bench for a D flip-flop or 4-bit counter - a frequent lab/exam item.

## Data Flow Modeling
- Uses continuous assignments: `assign y = (a & b) | c;`.
- The expression is evaluated continuously whenever an operand changes (concurrency, like hardware).
- Suited to combinational logic; can describe arithmetic with operators.

## Behavioral Level Modeling
- Uses procedural blocks: `initial` (executes once) and `always` (repeats).
- Blocking assignment (=) executes sequentially; non-blocking (<=) schedules updates for the end of the time step - the right choice for sequential logic.
- Control constructs: if-else, case/casex, for, while, repeat.
- Example: `always @(posedge clk) if (reset) q <= 0; else q <= d;` - a D flip-flop with synchronous reset.

## Tasks and Functions
- Function: returns a single value, no timing control, cannot call a task, executes in zero time - used for combinational expressions.
- Task: can have input, output and inout arguments, may contain timing controls, called from procedural code.
- Functions are synthesizable for combinational logic; tasks with delays generally are not.
- **Exam tip:** compare task vs function in a table (arguments, timing, return value, usage).

## Quick self-check
1. What is the difference between == and === in Verilog? - == may return X when operands contain X/Z; === compares including X and Z exactly.
2. Which block is used for sequential logic? - An always block triggered on a clock edge, with non-blocking assignments.
3. What does `timescale 1ns/1ps mean? - Time unit is 1 ns with precision 1 ps.
