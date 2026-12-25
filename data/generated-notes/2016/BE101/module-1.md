# Introduction to Electrical Engineering (BE101) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module establishes the language of circuit analysis: the circuit variables (charge, current, voltage, power and energy), the terminal behaviour of the three basic passive elements, and the ideal source models. It closes with electromagnetic induction, which explains how voltages are produced in coils and how self and mutual inductance store energy in a magnetic field.

## Circuit Variables and Elements
- **Electromotive force (emf), potential and voltage:** emf is the energy per unit charge supplied by a source; potential is energy per unit charge at a point; voltage (potential difference) is the work needed to move a unit positive charge between two points, measured in volts (V). Current is the rate of charge flow, $i = dq/dt$ (amperes).
- **Resistor:** the terminal relation is $v = iR$ (Ohm's law). Power dissipated is $p = vi = i^2R = v^2/R$.
- **Capacitor:** charge is related to voltage by $q = Cv$, so $i = C\,dv/dt$. A capacitor blocks dc in steady state (open circuit) and stores energy $w = \tfrac12 Cv^2$.
- **Inductor:** the terminal relation is $v = L\,di/dt$. An inductor opposes changes in current, is a short circuit for dc in steady state, and stores energy $w = \tfrac12 Li^2$.

## Independent Sources and Passive Sign Convention
- **Ideal voltage source:** maintains its specified voltage irrespective of the current through it; its V-I characteristic is a vertical line.
- **Ideal current source:** supplies a fixed current irrespective of the voltage across it; its V-I characteristic is a horizontal line.
- **Real sources:** a practical voltage source is an ideal source in series with internal resistance; a practical current source is an ideal source in parallel with internal resistance.
- **Passive sign convention:** when current enters the positive terminal of an element, the absorbed power $p = vi$ is positive (element consumes energy); if it leaves the positive terminal, the element delivers power. Applying this convention consistently avoids sign errors in KCL/KVL equations.

## Electromagnetic Induction
- **Faraday's law:** the induced emf in a coil equals the negative rate of change of flux linkage, $e = -N\,d\Phi/dt$.
- **Lenz's law:** the induced emf drives a current whose magnetic effect opposes the change producing it - this is the origin of the minus sign and of the mechanical opposition felt by generators.
- **Statically induced emf:** flux changes while the coil is stationary (e.g., a transformer winding). **Dynamically induced emf:** the conductor moves relative to a steady field, $e = Blv$, the basis of rotating machines.
- **Self and mutual inductance:** self inductance $L = N\Phi/i$; mutual inductance $M = N_2\Phi_{12}/i_1$ describes flux linking a second coil. The coupling coefficient $k = M/\sqrt{L_1L_2}$, with $0 \le k \le 1$.
- **Energy in inductance:** $w = \tfrac12 Li^2$ for a single coil; for coupled coils $w = \tfrac12 L_1i_1^2 + \tfrac12 L_2i_2^2 + Mi_1i_2$ (sign depending on the dot convention).

**Exam tip:** Be able to derive $e = -N d\Phi/dt$ from Faraday's law and state Lenz's law with a physical example - this is a frequent short-answer question.

## Quick self-check
1. What is the power absorbed by a $10\,\Omega$ resistor carrying 2 A? - $p = i^2R = 40$ W.
2. Why is an inductor an open circuit at the instant of switching? - Because current cannot change instantaneously, $v = L\,di/dt$ is initially large.
3. State the coupling coefficient for two coils with $L_1 = 4$ H, $L_2 = 9$ H and $M = 3$ H. - $k = M/\sqrt{L_1L_2} = 3/6 = 0.5$.
