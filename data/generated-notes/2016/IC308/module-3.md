# Process Control Instrumentation (IC308) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module looks inside the controller hardware - first electronic, then pneumatic - and then at the practical question of how to tune a loop and how to compare tuning methods.

## Electronic controllers
General features: an input amplifier, a set-point source, an error amplifier, the control algorithm (P, I, D), output limiting and manual/automatic transfer.

Single-mode and composite modes are built from operational amplifiers. For **P control**, the error is amplified with a feedback resistor setting the gain. For **PI control**, a capacitor in the feedback path integrates the error, giving reset action; anti-windup limits the integral when the output saturates. Derivative action uses a capacitor at the input to respond to rate of change.

## Pneumatic controllers
The heart is the **flapper-nozzle** amplifier: the flapper moves near a nozzle, changing nozzle back-pressure, which is amplified by a relay. A bellows measures the error, and feedback bellows determine the mode.

- **P:** proportional feedback bellows with a proportional band adjustment.
- **PI:** a restriction and capacitance in the feedback path give integral action.
- **PD/PID:** additional derivative restriction and bellows give rate action.

Pneumatic controllers are inherently safe in hazardous areas but are slower than electronic ones.

## Process loop tuning
Tuning chooses controller settings to give a good compromise between speed and stability.

- **Cohen-Coon method** - uses the process reaction curve (gain K, time constant τ, dead time θ) and formulae that give a quarter-amplitude response for a self-regulating process.
- **Ultimate cycle method (Ziegler-Nichols)** - with only P action, increase gain until sustained oscillation; the ultimate gain Ku and period Pu give, for PID, Kc = 0.6Ku, Ti = Pu/2 and Td = Pu/8.
- **Damped oscillation method** - tune for a specified decay ratio (often quarter-amplitude) directly.
- **Frequency response method** - use Bode or Nyquist plots to set a gain margin and phase margin.

**Comparing methods:** open-loop (reaction curve) methods are quick but sensitive to noise and nonlinearity; closed-loop methods are more accurate but require the loop to be run at the stability limit; Ziegler-Nichols settings are aggressive, while Cohen-Coon suits processes with moderate dead time. The best choice depends on dead time, noise and how much overshoot the process tolerates.

## Quick self-check
1. **What builds the error signal in a pneumatic controller?** The flapper-nozzle assembly with bellows feedback.
2. **What are Ku and Pu?** The ultimate gain and the period of sustained oscillation.
3. **Which is more aggressive, Ziegler-Nichols or a damped-oscillation tune to quarter amplitude?** Ziegler-Nichols is typically more aggressive.
