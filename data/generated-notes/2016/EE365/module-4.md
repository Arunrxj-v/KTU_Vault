# Digital System Design (EE365) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from gate-level design to VLSI design methodology and hardware description languages. It covers the VLSI design flow and design entry methods, VHDL data types and objects, the dataflow, behavioural and structural modelling styles, and VHDL constructs for combinational and sequential circuits.

## VLSI design flow and design entry
The VLSI design flow proceeds from specification to fabrication:
1. Specification and architecture design.
2. Design entry (RTL coding or schematic capture).
3. Functional simulation and verification.
4. Logic synthesis to a gate-level netlist.
5. Physical design: floorplanning, placement, routing.
6. Static timing analysis, back-annotation and post-layout simulation.
7. Fabrication and testing.

Design entry can be schematic (graphical gate/block capture) or HDL-based (textual, portable, and simulation-friendly). HDL descriptions can be technology-independent and retargetable.

## VHDL data types and objects
VHDL is a strongly typed language.
- Objects: signal (hardware connection, updated at end of delta cycle), variable (immediate update, local to a process), constant, and file.
- Scalar types: bit, boolean, integer, character, enumerated types; std_logic is the IEEE 1164 resolved type with values '0', '1', 'Z', 'X', etc.
- Composite types: arrays (e.g., std_logic_vector) and records.
- Port modes: in, out, inout, buffer.
- Libraries: ieee.std_logic_1164, ieee.numeric_std; entity declares the interface, architecture describes the behaviour.

**Exam tip:** Know why std_logic_vector arithmetic needs numeric_std: std_logic is not an arithmetic type.

## Modelling styles in VHDL
- Dataflow modelling: concurrent signal assignments that describe how data flows through the circuit, e.g., Y <= (A and B) or C; ideal for combinational logic.
- Behavioural modelling: processes with sequential statements (if, case, loop) that describe what the circuit does; can model both combinational and sequential logic and is used for high-level modelling/testbenches.
- Structural modelling: instantiation of components (gate primitives or submodules) and port mapping to build a hierarchy, mirroring a schematic netlist.

Mixed styles are common: an architecture may contain concurrent assignments, processes and component instances together.

## VHDL constructs for combinational circuits
- Concurrent assignment: Y <= A xor B after 5 ns;
- selected assignment: with SEL select Y <= A when "00", B when "01", '0' when others;
- process with sensitivity list implementing if/case logic.
Tiny example (2:1 mux):
```
with S select
  Y <= A when '0',
       B when '1';
```
For combinational processes, all inputs must appear in the sensitivity list (or use VHDL-2008 all), and every path must assign the output to avoid inferred latches.

## VHDL constructs for sequential circuits
- Clocked process: if rising_edge(clk) then ... end if;
- Asynchronous reset: check reset first (highest priority), then the clock edge.
- Inferred flip-flops and registers from signal assignments; counters, shift registers and FSMs are written as clocked processes with case statements for states.
Tiny example (D flip-flop with async reset):
```
process(clk, rst)
begin
  if rst = '1' then Q <= '0';
  elsif rising_edge(clk) then Q <= D;
  end if;
end process;
```

**Exam tip:** Never put both edges of the clock in a synthesizable design process; async reset in the sensitivity list is standard practice.

## Quick self-check
1. What is the difference between a signal and a variable in VHDL? - A signal updates at the end of a delta cycle and models a wire; a variable updates immediately and is local to a process.
2. Which modelling style uses concurrent assignments? - Dataflow.
3. Why does a combinational process need a complete sensitivity list? - Otherwise simulation misses input changes and synthesis may infer latches or mismatched hardware.
