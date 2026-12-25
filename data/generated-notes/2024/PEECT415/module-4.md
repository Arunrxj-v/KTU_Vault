# Digital Systems and VLSI Design (PEECT415) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the VLSI design flow and hardware description languages, focusing on VHDL. It covers design entry methods, VHDL modules and processes, modelling styles (dataflow, behavioural, structural), data types, operators and objects, synthesis and simulation, and VHDL code for combinational and sequential circuits.

## VLSI design flow
- Specification → architectural design → RTL design → logic synthesis → gate-level netlist → placement and routing (physical design) → timing/power analysis → fabrication → testing.
- Front-end: HDL coding, simulation, synthesis. Back-end: floorplanning, placement, routing, DRC/LVS, sign-off.
- Design reuse and IP cores shorten the cycle; each stage trades area, speed and power.

**Exam tip:** Draw the flow diagram and mark which stages are front-end vs back-end.

## Design entry
- Schematic entry: graphical gate/block capture - intuitive but hard to maintain for large designs.
- FSM entry: capture states and transitions graphically, generating logic automatically - good for control units.
- HDL entry (VHDL/Verilog): text-based, portable, synthesizable, supports hierarchy and reuse - the dominant method.

**Exam tip:** Compare the three entry methods in a small table (effort, portability, scalability).

## VHDL modules and processes
- An entity declares the interface (ports); an architecture describes the behaviour or structure.
- A process is a sequential statement inside an architecture that executes when a signal in its sensitivity list changes.
- Concurrent statements execute in parallel; sequential statements (if, case, loops) execute in order inside a process.
- Signals update at the end of a process (delta cycles), whereas variables update immediately.

**Exam tip:** Explain signal vs variable assignment semantics - a classic exam question.

## Modelling styles
- Dataflow: concurrent signal assignments with boolean expressions (e.g. y <= a and b or c).
- Behavioural: processes with if/case statements describing the algorithm (algorithmic level).
- Structural: instantiates lower-level components and connects them by port maps.
- Mixed styles are common in practice; synthesis tools accept all three.

**Exam tip:** Write the same 2:1 mux in all three styles - a very likely exam task.

## Data types and operators, objects
- Data types: bit, std_logic, std_logic_vector, integer, boolean, unsigned/signed (numeric_std), enumeration types.
- Operators: logical (and, or, not, xor), relational, arithmetic (+ − *), concatenation (&), shift operators.
- Objects: signals (hardware wires/registers), variables (local to a process), constants and files.
- std_logic has nine values including '0', '1', 'Z' (high impedance) and '-' (don't care), useful for modelling tri-state buses.

**Exam tip:** Prefer numeric_std over std_logic_arith - mention the portability reason.

## Synthesis and simulation
- Simulation verifies functionality: testbench generates stimulus, observes outputs via waveforms; event-driven simulation models delta delays.
- Synthesis translates RTL into gates/flip-flops: requires synthesizable constructs (avoid initial values, unbounded loops and non-synthesizable delays in compute logic).
- Post-synthesis simulation includes gate delays; static timing analysis checks setup/hold.

**Exam tip:** Distinguish simulation (functional) from synthesis (structural) - one sentence.

## VHDL code for combinational and sequential circuits
Combinational - 2:1 mux:
```vhdl
entity mux21 is
  port (a, b, s : in std_logic; y : out std_logic);
end mux21;
architecture dataflow of mux21 is
begin
  y <= (a and not s) or (b and s);
end dataflow;
```
Sequential - D flip-flop:
```vhdl
process(clk, rst)
begin
  if rst = '1' then q <= '0';
  elsif rising_edge(clk) then q <= d;
  end if;
end process;
```
A counter adds arithmetic inside the clocked process.

**Exam tip:** Always include asynchronous reset and rising_edge(clk) in sequential templates - forgetting them loses marks.

## Quick self-check
1. Difference between entity and architecture? One-line: The entity is the interface; the architecture is the implementation.
2. Signal vs variable? One-line: Signals update at the end of the process; variables update immediately.
3. Three VHDL modelling styles? One-line: Dataflow, behavioural and structural.
