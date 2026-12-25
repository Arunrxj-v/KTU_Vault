# ELECTRONIC DEVICES & CIRCUITS (CS207) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module begins with wave shaping using RC networks and diodes: differentiating and integrating circuits, clippers, clampers and voltage multipliers. It closes with a comparison of battery types. These circuits convert one waveform into another and are the building blocks of signal conditioning.

## Sinusoidal and Non-sinusoidal Wave Shapes
A sinusoidal wave v(t) = Vm·sin(ωt) has a single frequency, amplitude Vm and phase. Non-sinusoidal waves include square, triangular, sawtooth, pulse and exponential waveforms; they contain harmonics and are described by peak, average and RMS values, duty cycle, rise time and period. Wave-shaping circuits exploit the frequency content and the non-linear behaviour of diodes to transform such shapes.

## RC Differentiating Circuit
A series RC circuit with output across R acts as a differentiator when the time constant τ = RC is much smaller than the signal period. The capacitor passes only fast changes, so vout ≈ RC·dvin/dt. A square wave becomes positive and negative spikes; a triangular wave becomes a square wave. At low frequencies the same circuit behaves as a high-pass filter.

## RC Integrating Circuit
With output across C and τ much larger than the period, the circuit integrates: vout ≈ (1/RC)·∫vin dt. A square wave becomes a triangular wave, and a pulse becomes a slow ramp. It behaves as a low-pass filter, smoothing rapid transitions. The time constant relative to the period determines whether the circuit differentiates, integrates, or couples.

## Applications of RC Integrator and Differentiator
Differentiators detect edges and are used for pulse sharpening, trigger generation, and rate-of-change sensing. Integrators smooth noise, convert square waves to triangular waves, and implement analogue filtering and ramp generation. They are also common in control and measurement circuits, where the choice of τ sets the cutoff frequency.

## Clipping Circuits
Clippers (limiters) remove part of a waveform without changing its shape elsewhere. A positive clipper blocks the positive half-cycle, a negative clipper the negative half. Biased clippers use a DC source to shift the clipping level, producing a slice between two levels when two branches are combined. Applications include waveform shaping, protection of inputs, and noise limiting. Output amplitude is set by the diode drop and bias.

## Clamping Circuits
A clamper shifts the whole waveform up or down by a DC level without distorting it. During one half-cycle the diode conducts and charges the capacitor to the peak value; afterwards the capacitor holds that charge, offsetting the signal. A positive clamper pushes the signal upward so its minimum is near zero; a negative clamper pushes it down. Biased clampers add a reference source for a chosen offset. Applications include DC restoration and level shifting.

## Voltage Multipliers
A voltage doubler (a clamper followed by a peak detector) charges capacitors during alternate half-cycles, producing roughly 2Vm at the output. A cascade of such stages gives a tripler (3Vm) or higher multiplier. Diodes must withstand the cumulative reverse voltage, and capacitors are chosen for the load current and ripple. Multipliers are used where high DC voltage at low current is needed, such as CRTs and electrostatic devices.

## Batteries: Types and Comparison
Primary batteries (alkaline, zinc-carbon, lithium primary) are single-use; secondary batteries (lead-acid, lithium-ion, NiMH, NiCd) are rechargeable. Important parameters are nominal voltage per cell, energy density, power density, cycle life, self-discharge, memory effect, cost, and environmental impact. Lithium-ion offers high energy density but needs protection circuits; lead-acid is cheap and rugged but heavy; NiMH has largely replaced NiCd in consumer use.

## Quick self-check
1. What condition makes an RC circuit behave as a differentiator? τ = RC must be much smaller than the period of the input.
2. What is the difference between a clipper and a clamper? A clipper removes part of the waveform; a clamper shifts the entire waveform by a DC level.
3. What output does a voltage doubler produce? Approximately twice the peak input voltage (2Vm) under light load.
