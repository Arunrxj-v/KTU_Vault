# Fluid Machinery (ME206) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module treats positive-displacement pumps: reciprocating pumps, their slip and indicator diagrams, air vessels, multi-cylinder and multistage pumps, and a range of pumping devices such as hydraulic rams and gear pumps.

## Reciprocating pumps: single and double acting

A reciprocating pump uses a piston in a cylinder with suction and delivery valves.

- **Single acting:** one delivery per revolution; theoretical discharge \(Q_{th} = A L N/60\).
- **Double acting:** two deliveries per revolution; \(Q_{th} = 2 A L N/60\) (neglecting rod area).
- Work done per second against a delivery head \(H\): \(\rho g Q H\).

**Exam tip:** Use consistent units (N in rpm, A in m², L in m) before plugging into the discharge formula.

## Slip, negative slip, work required and efficiency

- **Slip** = theoretical discharge − actual discharge; percentage slip \(= \frac{Q_{th}-Q_a}{Q_{th}}\times100\).
- **Negative slip** occurs when the actual discharge exceeds the theoretical when pipe inertia makes actual discharge exceed theoretical.
- **Work required** = work against suction head + work against delivery head + friction; efficiency \(\eta = \frac{\rho g Q_a H}{P}\).


## Indicator diagram, acceleration head

The indicator diagram plots pressure head in the cylinder against stroke.

- The positive rectangle area is the steady-flow work; the slanted lines show the effect of acceleration and friction.
- **Acceleration head:** \(h_a = \frac{L A}{g a}\cdot \alpha\), where \(L\) is pipe length, \(A\) cylinder area, \(a\) pipe area and \(\alpha\) piston acceleration; more precisely for the suction pipe \(h_a = \frac{L_s}{g}\frac{A}{a_s}\omega^2 r\cos\theta\).
- Friction head \(h_f = \frac{f L}{D}\frac{v^2}{2g}\) varies with piston speed.
- The diagram may dip below the vapour-pressure line, causing separation (cavitation).

**Exam tip:** Acceleration head is maximum at the beginning of the stroke (maximum acceleration), not at maximum velocity.

## Speed calculation

Speed is limited by the condition that the minimum pressure in the cylinder must remain above vapour pressure:

- Compute the minimum suction head including acceleration and friction.
- Set it equal to (or above) the vapour pressure head.
- Solve for \(N\) given the stroke length \(L = 2r\), since acceleration head scales with \(N^2\).

## Air vessels and their purposes

An air vessel is a closed chamber of compressed air connected to the suction or delivery pipe.

- It smooths the pulsating flow and reduces acceleration head.
- It gives nearly uniform velocity in the pipe, reducing friction losses.
- It allows higher speeds and saves work: the saved work is approximately the difference between the slanted and the straight-line indicator diagrams over a stroke.

With a delivery air vessel, the pump essentially delivers against a constant head, and the friction work is reduced to a small constant value.

## Multi-cylinder and multistage pumps

- **Multi-cylinder** (duplex, triplex, etc.): cranks staggered so discharges overlap, giving smoother flow.
- **Multistage:** several impellers or cylinders in series for higher heads.

## Pumping devices: hydraulic ram, accumulator, intensifier, jet pumps, gear, vane and lobe pumps

- **Hydraulic ram:** uses a sudden deflection of flowing water to drive a portion of it to a higher level; the pressure rise comes from the momentum change (water hammer).
- **Accumulator:** stores pressurized fluid (weighted, spring-loaded or gas-loaded) to smooth supply and absorb shocks.
- **Intensifier:** a small-area piston multiplies pressure using Pascal's principle.
- **Jet pump:** uses a high-velocity jet to entrain and pump another fluid by momentum transfer.
- **Gear pump:** positive displacement with meshing gears; **vane pump:** sliding vanes in a rotor; **lobe pump:** rotating lobes.

**Exam tip:** For the hydraulic ram, the key quantities are the drive head, the lift, and the waste-valve action; describe the cycle in words before computing.

## Quick self-check

1. **What causes negative slip?** Inertia effects in the pipes adding to the actual discharge when suction pipe is long and delivery short.
2. **What is the purpose of an air vessel?** To smooth flow and reduce acceleration and friction heads, saving work.
3. **How does a hydraulic ram work?** It uses the momentum of flowing water stopped suddenly to raise part of the water to a higher level.

