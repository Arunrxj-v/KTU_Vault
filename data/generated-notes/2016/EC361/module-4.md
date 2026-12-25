# Digital System Design (EC361) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the VLSI design flow, design entry by schematic, VHDL data types and objects, the three modelling styles (dataflow, behavioural, structural), and VHDL constructs for combinational and sequential circuits.

## VLSI design flow
- Specification → design entry → simulation (functional) → synthesis → gate-level netlist → placement and routing → timing/power analysis → fabrication → testing.
- **Front-end:** HDL coding, verification, synthesis. **Back-end:** physical design (floorplanning, placement, routing, DRC/LVS).
- ASIC vs FPGA: FPGAs are reconfigurable and faster to market; ASICs are cheaper at volume.
- Design verification is usually the dominant effort - testbenches matter as much as the design.

## Design entry: schematic
- Graphical capture with gates, flip-flops and macros; intuitive and close to hardware.
- Drawbacks: poor portability, hard to maintain and simulate at large scale, library-dependent.
- Modern flow: HDL text entry plus schematic for top-level integration and block diagrams.

## VHDL data types and objects
- **Data types:** `bit`, `bit_vector`, `std_logic`, `std_logic_vector` (IEEE 1164 for resolved 9-value logic: 0,1,X,Z,U,...), `integer`, `boolean`, `real`, `character`, `time`, plus user-defined enumerated types.
- **Objects:**
  - `signal` - hardware wire-like; updates at the end of the simulation cycle (`<=`).
  - `variable` - software-like; updates immediately (`:=`), used inside processes.
  - `constant` - fixed value.
- **Entity** declares ports; **architecture** contains the behaviour/structure.
- **Exam tip:** define the entity/architecture pair - it is the minimum legal VHDL design unit.

## Modelling styles in VHDL
- **Dataflow:** concurrent signal assignment; describes how data flows, e.g. `y <= (a and b) or c;`.
- **Behavioural:** `process` with sequential statements (`if`, `case`, loops); highest level, synthable subset must be respected.
- **Structural:** instantiate lower-level components and wire them with port maps, like a netlist.
- Any design can mix the styles - e.g. structural top level and behavioural sub-blocks.

## VHDL constructs for combinational circuits
```vhdl
library ieee; use ieee.std_logic_1164.all;
entity mux4 is
  port (d : in std_logic_vector(3 downto 0);
        s : in std_logic_vector(1 downto 0);
        y : out std_logic);
end mux4;
architecture behavioral of mux4 is
begin
  process (d, s)
  begin
    case s is
      when "00" => y <= d(0);
      when "01" => y <= d(1);
      when "10" => y <= d(2);
      when others => y <= d(3);
    end case;
  end process;
end behavioral;
```
- Concurrent alternatives: `with s select y <= ...`, conditional assignment `y <= a when sel = '1' else b;`.
- Avoid incomplete assignments in a process - they imply latches.

## VHDL constructs for sequential circuits
```vhdl
process (clk, reset)
begin
  if reset = '1' then q <= "0000";
  elsif rising_edge(clk) then
    q <= d;
  end if;
end process;
```
- Use `rising_edge(clk)` / `falling_edge`; asynchronous reset in the sensitivity list, synchronous reset inside the clock branch.
- Don't mix blocking and non-blocking styles; use signals with `<=` for registers.
- Testbench: instantiate DUT, generate clock, apply stimulus, assert outputs.

## Quick self-check
1. What is the difference between a signal and a variable in VHDL? - A signal updates at the end of the cycle; a variable updates immediately.
2. Which modelling style uses component instantiation? - Structural.
3. Which construct infers a flip-flop? - A process sensitive to a clock edge with `rising_edge(clk)`.
