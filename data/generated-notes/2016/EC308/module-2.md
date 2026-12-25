# EMBEDDED SYSTEMS (EC308) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Every embedded system is built around a processing core, a memory subsystem and interfaces to the physical world. This module looks at the hardware choices behind that core - general-purpose processors, domain-specific processors and hardened logic in the form of ASICs and PLDs - and at how memory is chosen for an embedded design. It closes with an introduction to sensors and actuators, the elements that connect computation to real-world signals.

## Core of the Embedded System
The core executes the program and typically contains a CPU, on-chip memory (cache, RAM, ROM) and peripherals. Around it sit the power supply, clock and reset circuitry, external memory, communication interfaces, I/O and application-specific hardware.

- The core dictates performance, power draw and cost.
- Peripherals (timers, UART, ADC, PWM) are usually integrated on-chip to reduce board area.
- The choice of core is made early and is hard to change later.

## General Purpose and Domain Specific Processors
- **General Purpose Processors (GPP):** flexible, programmable in C/C++, with a broad instruction set and caches. Easy to retarget, but less power- and silicon-efficient for a fixed task.
- **Domain Specific Processors:** tuned for one class of workload.
  - **Microcontrollers:** CPU + memory + peripherals on one chip; the workhorse of embedded design.
  - **DSPs:** Harvard architecture with multiply-accumulate hardware and circular addressing, suited to filtering and transforms.
  - **Graphics and network processors** target similarly narrow workloads.

- **ASICs (Application Specific Integrated Circuits):** custom silicon optimized for exactly one function. Highest performance per watt and lowest unit cost at high volume, but very high NRE cost and a long design cycle - only justified for large production runs.
- **PLDs (Programmable Logic Devices, including CPLDs and FPGAs):** configurable logic that can be reprogrammed after manufacture. They trade unit cost and power for flexibility, fast time to market and field upgrades.
- **COTS (Commercial Off-The-Shelf) components:** standard, mass-produced parts. Cheap and immediately available, but may carry excess features and limited long-term support.

**Exam tip:** Compare ASIC, FPGA and COTS on NRE cost, unit cost, flexibility and time to market - a very common question.

## Memory - ROM and RAM
- **ROM** variants keep their contents without power:
  - **Masked ROM:** programmed at manufacture, cheapest at volume, no changes possible.
  - **PROM / EPROM / EEPROM:** one-time or electrically erasable programming.
  - **Flash:** block-erasable, fast to read, limited write cycles - used for firmware and data logging.
- **RAM** is volatile working storage:
  - **SRAM:** fast, no refresh, but large (six transistors per bit) - used for caches and small buffers.
  - **DRAM:** dense and cheap but needs refresh and is slower - used for larger buffers and displays.
  - **NVRAM / FRAM:** retain data when power is lost.

**Exam tip:** Remember that code normally executes from flash or ROM, while stack, heap and variables need RAM.

## Memory According to the Type of Interface
- **Directly addressed (parallel) memory:** full address and data bus; fastest, but many pins.
- **Serial-interfaced memory:** SPI and I2C EEPROMs, serial flash; few pins, slower, common for configuration data.
- **Memory-mapped I/O:** peripherals appear as addresses in the same space as memory.

## Memory Selection for Embedded Systems
Selection criteria include capacity, access time, volatility, endurance and write cycles, power consumption, interface width, cost per kilobyte and availability. A typical design uses flash for code, SRAM for the stack and hot buffers, and a serial EEPROM for calibration data.

## Introduction to Sensors and Actuators
- **Sensors** convert physical quantities (temperature, light, pressure, position) into electrical signals. Examples: thermistor, LDR, MEMS accelerometer, ultrasonic distance sensor, Hall sensor.
- Signal conditioning (amplifier, filter, ADC) turns the raw output into something the processor can read.
- **Actuators** convert electrical commands back into physical action: DC and stepper motors, relays, solenoids, LEDs, piezo buzzers, servos.

**Exam tip:** In a block-diagram question, show sensor → signal conditioning → ADC → processor → DAC/PWM driver → actuator.

## Quick self-check
1. *When is an ASIC preferred over an FPGA?* - At very high production volume, where the lower unit cost and power eventually repay the high NRE and design cost.
2. *Why does an embedded system usually need both flash and SRAM?* - Flash holds non-volatile code and constants; SRAM provides fast writable space for stack, heap and variables.
3. *What is the role of an actuator?* - It converts a processor command into physical action such as motion, heat or light.
