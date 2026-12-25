# Computer Organization (ITT204) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module looks at how a CPU communicates with the outside world: external devices, I/O modules, the three transfer techniques (programmed I/O, interrupts, DMA), and the embedded peripherals found in microcontrollers.

## External devices
Peripherals connect through an I/O module and exchange data as bits over cables or buses. Typical kinds:

- **Human interface** - keyboard, mouse, display.
- **Storage** - disk, SSD, flash.
- **Communication** - network, serial links.

Each device has a controller with data, status and control registers, and a set of commands it understands.

## I/O modules
An **I/O module** (controller) bridges the system bus and one or more devices. It holds registers, converts serial/parallel formats, buffers data for speed mismatch, and generates interrupts or DMA requests. Registers appear to the CPU either as **memory-mapped I/O** (accessed with normal load/store addresses) or **port-mapped I/O** (special instructions, e.g. x86 `in`/`out`).

## Programmed I/O
The CPU drives the whole transfer: it writes a command, then polls the status register until the device is ready, then reads or writes the data register.

```
while (status & BUSY);
data = device_data;
```

Simple and predictable, but the CPU is tied up for the entire transfer - wasteful when devices are slow.

## Interrupt-driven I/O
The device raises an **interrupt request** when ready or done. The CPU finishes the current instruction, saves minimal state, and runs an interrupt service routine (ISR) that moves the data and acknowledges the device. Vectored interrupts jump directly to the right handler; priorities resolve simultaneous requests.

Advantages: the CPU can do useful work between events. Costs: interrupt overhead per item, and race conditions requiring careful masking.

**Exam tip:** explain the sequence - device asserts IRQ → CPU acknowledges → ISR runs → return from interrupt - and contrast it with polling.

## Direct Memory Access
A **DMA controller** takes ownership of the bus and transfers a block between a device and memory without CPU involvement. The CPU sets up source, destination, length and direction, then continues; a single interrupt signals completion. It is ideal for disks, network cards and displays. Bus arbitration (cycle stealing or burst mode) decides how DMA shares the bus with the CPU.

## Embedded I/O systems
Microcontrollers integrate peripherals on-chip:

- **General Purpose I/O (GPIO):** individually configured pins (input/output, pull-up, alternate function). A register holds direction, another holds values.
  ```c
  GPIOA->MODER |= 1 << 10;   /* PA5 as output */
  GPIOA->ODR   |= 1 << 5;    /* drive high */
  ```
- **Serial I/O:** **UART** (asynchronous, start/stop bits, baud rate), **SPI** (synchronous, master/slave, MISO/MOSI/SCLK/CS), **I2C** (two-wire, addressed devices, SDA/SCL).
- **Other peripherals:** timers/counters, ADC/DAC, PWM, watchdog, real-time clock, interrupt controllers.

**Exam tip:** for a sensor question, say whether it needs parallel GPIO, an ADC, or a serial bus (I2C/SPI/UART) and why (number of wires, distance, device support).

## Quick self-check
1. What is the main advantage of DMA over programmed I/O? The CPU is free during block transfers.
2. Which I/O method uses a status register loop? Programmed I/O (polling).
3. How does memory-mapped I/O differ from port-mapped I/O? Device registers share the memory address space versus a separate port space with special instructions.
