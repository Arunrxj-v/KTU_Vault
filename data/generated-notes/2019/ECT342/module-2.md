# EMBEDDED SYSTEMS (ECT342) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about the hardware skeleton of an embedded system: the processing core, the memory hierarchy and the interfaces to the physical world. It compares general-purpose and domain-specific processors and weighs ASICs, PLDs and off-the-shelf parts. It then treats ROM/RAM choices, memory interfaces, memory selection and finally sensors and actuators.

## Core of the Embedded System
The core is the processor that executes the embedded program, supported by:

- on-chip memory (flash, SRAM, sometimes cache)
- clock generation and reset control
- power supply and brown-out detection
- timers, watchdog and interrupt controller
- peripherals: UART/SPI/I2C, ADC/DAC, PWM, GPIO, USB, Ethernet, radio

The designer's job is to pick a core with just enough resources - extra capability costs money and power.

## General Purpose and Domain Specific Processors
- **GPP:** wide instruction set, cache, MMU and a high clock - flexible but inefficient in power and die area per function.
- **Domain specific:** optimized for a class of algorithms.
  - **Microcontroller unit (MCU):** CPU + flash + RAM + peripherals, the default for control.
  - **Digital signal processor (DSP):** MAC unit, Harvard buses, barrel shifter and saturation arithmetic - ideal for FIR filtering and FFTs.
  - **Media/graphics processors and network processors.**
- **ASIC:** a custom chip for one product. Best performance/power/cost at very high volume, but huge NRE (mask set) and a long lead time.
- **PLD (CPLD/FPGA):** programmable logic. No mask cost and reconfigurable in the field, at higher unit cost and power; excellent for prototypes, low volume and evolving standards.
- **COTS:** buying ready-made modules and boards shortens development. Advantages are availability and certification support; drawbacks are size, power and long-term availability.

**Exam tip:** A popular question gives scenarios and asks which core you would recommend - answer with ASIC/FPGA/COTS plus one sentence on volume, flexibility and time-to-market.

## Memory - ROM
- **Mask ROM:** content fixed during fabrication; cheapest per bit at volume; no field update.
- **PROM:** one-time programmable (fuses).
- **EPROM:** erasable by UV light - obsolete but historically important.
- **EEPROM:** byte-erasable, about 10⁵ to 10⁶ cycles - for parameters.
- **Flash:** erased in blocks, fast to read, about 10⁴-10⁵ cycles - for code and logs. NOR for execute-in-place, NAND for density.

## Memory - RAM
- **SRAM:** 6T cell, fast, no refresh, used for caches and hot data; costly per bit.
- **DRAM / SDRAM:** 1T cell with refresh, dense and cheaper; used for frame buffers and OS-backed systems.
- **PSRAM (pseudo-static):** DRAM with an internal refresh controller.
- **NVRAM / battery-backed SRAM / FRAM:** retain contents without power.

## Memory According to the Type of Interface
- **Parallel (address/data bus):** wide bandwidth, many pins - the classic external SRAM/NOR flash interface.
- **Serial (SPI, I2C, QSPI, eMMC):** few pins, slower, easy to route - the norm for small boards.
- **DDR interfaces:** high speed, requiring matched-length routing, termination and training.
- **Memory-mapped peripherals:** registers appear at addresses, so ordinary load/store instructions perform I/O.

## Memory Selection for Embedded Systems
Decide using: capacity, speed (access time versus CPU clock, wait states), volatility, write endurance, power (standby/active), interface, temperature grade, package size, cost and multi-source availability. A typical mix: NOR flash for boot code, SDRAM for runtime, EEPROM for calibration and an SD/eMMC card for bulk logging.

## Introduction to Sensors and Actuators
**Sensors** (input transducers):
- Temperature: thermistor, RTD, thermocouple, digital LM75/DS18B20.
- Light: LDR, photodiode, camera sensor.
- Motion: accelerometer/gyroscope (MEMS), Hall sensor, ultrasonic, PIR.
- Others: pressure, humidity, current (shunt + amplifier), force.

Compare them by range, sensitivity, linearity, accuracy, resolution, response time, drift, power and interface (analog or digital).

**Actuators** (output transducers):
- Electro-mechanical: DC/stepper/servo motors, solenoids, relays.
- Thermal: heaters, Peltier elements.
- Optical/acoustic: LEDs, displays, buzzers, speakers.
- Hydraulic/pneumatic valves.

The processor drives them through drivers (H-bridges, transistors, relays) and often closes a feedback loop with a sensor.

**Exam tip:** In a block-diagram question, don't omit the signal-conditioning block (amplifier + filter) and the driver block - they are the marks people forget.

## Quick self-check
1. *Why is SRAM used for a stack while flash holds code?* - The stack must be fast and writable; flash is non-volatile but slow to write and limited in endurance.
2. *Give one advantage of an FPGA over an ASIC.* - No mask NRE cost and reconfigurability, which suits low volume and evolving designs.
3. *Classify a stepper motor.* - It is an actuator: it converts electrical pulses into discrete mechanical motion.
