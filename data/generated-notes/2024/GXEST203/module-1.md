# Foundations of Computing: From Hardware Essentials to Web Design (GXEST203) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the hardware picture of a computer: processor, memory hierarchy, motherboard, peripherals, storage, buses, firmware and the boot process. The aim is to see how the pieces fit and how data flows between them.

## CPU and memory hierarchy
The **CPU** executes instructions: it fetches them, decodes them and performs arithmetic, logic and control operations. Memory is organized as a **hierarchy** trading speed against size and cost:
- **Registers** - fastest, inside the CPU, a few words.
- **Cache** (L1/L2/L3) - small, very fast SRAM holding recently used data.
- **RAM** - main memory, volatile, holds programs and data while running.
- **Virtual memory** - an abstraction that lets a program use more address space than physical RAM, backed by disk (paging/swapping).
Data locality makes the hierarchy work: a small fast level near the CPU hides the slowness of larger levels.

## Motherboard, interface cards and buses
The **motherboard** is the main circuit board that connects CPU, memory, chipset, storage and expansion slots.
- **Interface cards** (network, graphics, sound) plug into expansion slots and add capability.
- **Buses** are shared communication paths: the address bus carries locations, the data bus carries contents, and the control bus carries signals (read/write, interrupt, clock).
- Wider data bus and higher clock give higher transfer rate.

## Computer peripherals and I/O devices
**Peripherals** are devices attached to the computer for input, output or storage: keyboard, mouse, scanner, monitor, printer, speakers, cameras. They connect through USB, HDMI, network or wireless interfaces. **I/O communication** moves data between the CPU and these devices, using programmed I/O, interrupts or direct memory access (DMA); **device management** is the job of the operating system through drivers.

## Storage devices
- **HDD:** magnetic platters and moving heads - cheap per GB, mechanical delay.
- **SSD:** flash memory, no moving parts - much faster, silent, more expensive per GB.
- **Optical drives:** CD/DVD/Blu-ray read by laser.
Storage is non-volatile: it keeps data when power is off, unlike RAM.

## Firmware and the boot process
**Firmware** is software stored in non-volatile memory (BIOS/UEFI chip on the motherboard) that starts the hardware.
Boot sequence:
1. Power-on: CPU starts executing firmware.
2. **POST** (power-on self-test) checks hardware.
3. Firmware locates a bootable device and loads the **bootloader**.
4. The bootloader loads the operating system kernel into RAM, and the OS takes control.
**Exam tip:** Distinguish firmware (permanent, hardware-level) from the OS (loaded into RAM at boot).

## Quick self-check
1. Order of the memory hierarchy by speed? — Registers, cache, RAM, virtual memory (disk).
2. What is the role of the data bus? — It carries the actual data between CPU, memory and I/O.
3. What does POST do? — Tests hardware before loading the bootloader.
