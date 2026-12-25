# FPGA BASED SYSTEM DESIGN (ECT393) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module puts the design flow together with complete Xilinx-based system examples - a traffic light controller and a real-time clock - plus peripheral interfacing (keyboard, LCD) and an overview of commercial FPGA families from Xilinx, Altera and Actel.

## System Design Example: Traffic Light Controller
- Specification: control red/yellow/green for a highway and a side road, with a timer and a sensor input to extend the highway green when no side-road car waits.
- Design as a finite state machine (FSM): states such as Highway Green, Highway Yellow, Side Road Green, Side Road Yellow, with a counter to time each state.
- Moore machine: outputs (lights) depend on the state; the timer and car sensor drive transitions.
- Verilog: state register (always @ posedge), next-state logic (case), output logic, plus a divider to turn a board clock into seconds.
- **Exam tip:** draw the state diagram and the FSM block diagram, then map states to light patterns.

## System Design Example: Real Time Clock (RTC)
- Displays hours-minutes-seconds (HH:MM:SS) continuously on 7-segment displays or an LCD.
- Cascaded counters: seconds count 0-59 (mod 60), minutes 0-59, hours 0-23 (mod 24); a clock divider generates the 1 Hz tick from the board oscillator (e.g. 50 MHz).
- Each digit is a BCD counter driving a 7-segment decoder (a-g segments).
- Multiplexed display refresh needs a fast scan rate (> 50 Hz) to avoid flicker.
- Optional: set buttons for time adjustment, debounced and synchronized to the clock.

## Interfacing: Keyboard
- Matrix keyboard: rows driven, columns read; a key press shorts one row-column pair.
- Scanning FSM drives each row in turn and checks columns; key identification comes from (row, column) position.
- Debouncing: ignore contact bounce with a timer or a simple counter; synchronize the asynchronous key signal with two flip-flops.
- Key codes are then translated and passed to the application.

## Interfacing: LCD
- Character LCDs use the HD44780-compatible controller: data bus D0-D7 (or 4-bit mode), RS (register select: command/data), R/W and E (enable strobe).
- Sequence: initialize the controller with commands, then write characters; each operation requires setup time and an E pulse.
- Typical commands: clear display, return home, set cursor, entry mode, display on/off.
- Busy-flag checking or a fixed delay ensures the LCD keeps up.
- **Exam tip:** list the pin functions (RS, R/W, E, D0-D7) and the initialization sequence.

## Commercial FPGAs: Xilinx, Altera, Actel
- Xilinx (AMD): Spartan-6/7 (cost-optimized), Artix-7 (low power), Kintex-7 (price/performance), Virtex-7 (high performance), Zynq (ARM + FPGA SoC), UltraScale series; SRAM-based.
- Altera (Intel): Cyclone (low cost), Arria (mid-range), Stratix (high performance), MAX (CPLD/FPGA), Agilex (current); SRAM-based with embedded memory and DSP blocks.
- Actel (Microchip): ProASIC/IGLOO/Fusion families based on flash configuration - non-volatile, low power, secure, radiation tolerant.
- Differences: configuration technology, logic density, embedded resources (DSP, BRAM, transceivers), power and cost.

## Quick self-check
1. What FSM type is natural for a traffic light controller? - A Moore machine, since light outputs depend on the state.
2. How is a 1 Hz tick derived from a 50 MHz clock? - By a counter that divides by 50,000,000 (toggles every 25,000,000 counts).
3. Which LCD signals distinguish a command from data? - RS (0 = command, 1 = data), with E as the enable strobe.
