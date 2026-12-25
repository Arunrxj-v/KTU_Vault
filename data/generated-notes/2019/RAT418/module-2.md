# Mechatronic System Design (RAT418) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the hardware building blocks of a mechatronic system: mechanical components such as actuators, sensors and structures, their selection criteria and compatibility, and electronic components including microcontrollers, sensors and signal-conditioning circuits. It closes with the interfacing techniques and circuit design needed to integrate the two domains.

## Mechanical Components
- **Actuators** convert energy into motion: DC motors, stepper motors, servo motors, BLDC motors, pneumatic and hydraulic cylinders, piezo actuators and solenoids.
- **Mechanical structures**: frames, linkages, bearings, gears, shafts, cams, lead screws and belts.
- **Sensors** measure position, velocity, force, torque, temperature and proximity.

Key points:
- Actuator selection depends on load torque, speed, duty cycle, accuracy, backdrivability and cost.
- Stepper motors give open-loop position control in discrete steps; servo motors use feedback for closed-loop accuracy.
- Stiffness, damping, backlash and natural frequency of the structure directly limit the achievable control bandwidth.

**Exam tip:** compare stepper vs servo - stepper: open loop, cheap, no feedback, may lose steps; servo: closed loop, encoder feedback, higher dynamic performance, costlier.

## Selection Criteria and Compatibility
- Power/force, speed, precision, repeatability, size and weight required.
- Environment: temperature, dust, vibration, IP rating.
- Electrical compatibility: voltage, current, driver type; mechanical compatibility: mounting, coupling, shaft.
- Control compatibility: sensor resolution, controller I/O, sampling rate.
- Cost, availability and maintainability.

Example: for a robot-arm joint, compute the required torque including gear ratio and a safety factor, check the speed-torque curve, then match driver and encoder.

## Electronic Components
- **Microcontrollers / DSP / FPGA** are the brain: CPU, memory, ADC/DAC, timers, and communication peripherals (UART, SPI, I2C, CAN).
- **Sensors**: analog (potentiometer, thermistor, strain gauge, LVDT) and digital (encoder, Hall, ultrasonic, IMU).
- **Signal conditioning**: amplification, filtering, linearisation, isolation and level shifting; Wheatstone bridges for strain gauges.

Key points:
- ADC resolution sets the smallest measurable change: resolution = Vref / 2^n.
- An anti-aliasing filter must precede sampling; sample at least twice the highest frequency of interest (Nyquist).
- Opto-isolation protects the controller from high-voltage actuator noise.

## Interfacing Techniques
- Digital I/O for switches and relays; PWM for motor speed and DAC-like outputs.
- H-bridge driver for bidirectional DC motor control.
- Serial buses for distributed sensors.
- Relay/transistor/MOSFET switching; flyback diode for inductive loads.
- Proper grounding and shielding to avoid noise.

**Exam tip:** draw the H-bridge with four switches and explain that diagonal pairs conduct to reverse the voltage across the motor.

## Circuit Design for Integration
- Separate power and signal grounds; use star grounding.
- Place decoupling capacitors near IC pins.
- Debounce mechanical switches (RC or software).
- Choose drivers rated above the stall current.

## Quick self-check
1. Give two differences between stepper and servo motors. - Stepper is open-loop and stepwise; servo is closed-loop with feedback and better dynamics.
2. What limits the bandwidth of a mechanical structure? - Its natural frequency, stiffness, damping and backlash.
3. Why is an anti-aliasing filter needed before an ADC? - To remove frequencies above half the sampling rate so they do not fold into the measured signal.
