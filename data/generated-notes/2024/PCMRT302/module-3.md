# Electrical Machines & Drives (PCMRT302) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module has two halves: special electrical machines (universal, stepper, servo and synchronous motors) and an introduction to power electronics centred on the SCR and controlled rectifiers. It links machine applications to the switching devices that now control them.

## Universal, stepper and servo motors
- **Universal motor:** a series-wound DC motor that runs on AC or DC; high speed and high starting torque make it ideal for mixers, drills and vacuum cleaners.
- **Stepper motor:** moves in discrete steps, ideal for open-loop position control (printers, CNC axes). Types include variable reluctance, permanent magnet and hybrid; step angle = 360°/(steps per revolution).
- **Servomotor:** a small motor with feedback (position/speed sensor) used in control systems; the mechanism senses error and drives the motor until the error is zero.
- **Synchronous motor:** runs at exactly synchronous speed N_s = 120f/P; it needs a DC field supply and has no starting torque unless provided with starting means (damper winding or VFD).

## SCR: symbol, construction and modes of operation
- The **silicon controlled rectifier** is a four-layer (PNPN) thyristor with anode, cathode and gate terminals; the symbol shows a diode with a gate.
- **Modes of operation:** reverse blocking (anode negative), forward blocking (anode positive, gate off), and forward conduction (gate pulse applied).
- Once conducting, the gate loses control: it turns off only when the current falls below the holding current (natural commutation) or by forced commutation.
- Latching current is the minimum anode current at turn-on; holding current is the minimum to stay on.

## SCR V-I characteristics
- In reverse blocking, a small leakage current flows until reverse breakdown.
- In forward blocking, a small off-state current flows until the forward breakover voltage; a gate current lowers the breakover voltage and turns the device on.
- After firing, the characteristic is like a diode: low on-state voltage drop (1-2 V) and high forward current.
- Ratings include average on-state current, peak reverse voltage and dv/dt and di/dt limits.

**Exam tip:** Gate control only turns the SCR on, never off. Remember that when explaining any SCR circuit.

## Controlled rectifiers
- **Single-phase half-wave controlled rectifier with R load:** the SCR conducts for the part of the positive half-cycle after firing angle α. Average output voltage V_o = (V_m/2π)(1 + cos α), with V_m the peak supply voltage.
- **Fully controlled bridge rectifier with R load:** four SCRs, two conducting each half-cycle. V_o = (2V_m/π) cos α; the output falls to zero at α = 90° for R load.
- Firing angle controls the average output; a larger α gives a smaller output voltage.
- With an inductive load the output can go negative, allowing inverter operation; a freewheeling diode improves the waveform.

## Basic inverter concept
- An **inverter** converts DC to AC using switching devices (SCR with commutation, MOSFET, IGBT).
- A basic bridge inverter alternates the load connection, producing a square-wave output; switching frequency sets the output frequency.
- Inverters are used in UPS systems, variable-frequency drives and solar power conversion; PWM shapes the output towards a sinusoid.

## Quick self-check
1. What is a stepper motor used for? - Open-loop discrete position control.
2. How does an SCR turn off? - When anode current falls below the holding current (or by forced commutation).
3. What does the firing angle control in a controlled rectifier? - The average DC output voltage.
