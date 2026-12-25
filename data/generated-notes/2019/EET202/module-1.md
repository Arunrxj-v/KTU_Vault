# DC Machines & Transformers (EET202) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module begins with the construction and winding of DC machines, then develops the DC generator: its emf equation, classification, steady-state equations and characteristics. It closes with armature reaction, commutation, losses, efficiency and parallel operation.

## Construction of DC machines
- Field system: poles with field windings on a yoke.
- Armature: laminated core with slots carrying the winding.
- Commutator and brushes connect the rotating armature to the external circuit.
- Armature windings are closed, double-layer coils; lap winding has parallel paths equal to poles (p = a, suited to high current), while wave winding has two parallel paths (a = 2, suited to high voltage). Simplex windings are progressive here (commutator pitch yc = +1 for lap).

## EMF equation of a DC generator
E = (P * phi * N * Z) / (60 * A), where P = poles, phi = flux per pole (Wb), N = speed (rpm), Z = number of armature conductors, A = number of parallel paths. A = P for lap, A = 2 for wave.
**Exam tip:** Numerical - check whether the machine is lap or wave before choosing A.

## Classification and steady-state equations
Generators are separately excited, shunt, series or compound.
- Separately excited: E = V + Ia Ra; V = E - Ia Ra.
- Shunt: E = V + Ia Ra and Ia = IL + Ish, with Ish = V/Rsh.
- Series: Ia = IL = Ish, E = V + Ia (Ra + Rse).
- Compound machines add series-field effects to the shunt field.

## Shunt generator characteristics
- Magnetisation curve (no-load): E versus If at constant speed; rises with saturation.
- Critical field resistance: the field-circuit resistance above which voltage cannot build up at a given speed.
- Critical speed: the speed below which the generator fails to build up at a given field resistance.
- Load characteristics: externally V-versus-IL, internally E-versus-Ia; armature reaction and Ia Ra cause drooping voltage.
- Voltage build-up requires residual magnetism, field aiding it, and field resistance below critical.

## Armature reaction and commutation
Armature current creates a field that distorts the main flux. It has a cross-magnetising component (shifts the neutral axis) and a demagnetising component (weakens the net flux). Remedies: compensating windings in pole shoes, interpoles (whose polarity matches the commutating coil), and brush-shift adjustment. Commutation is the reversal of current in a coil during brush contact; incomplete commutation causes sparking.

## Power flow, losses and efficiency
- Losses: copper losses (armature and field), core loss (hysteresis + eddy current), mechanical (friction and windage).
- Input mechanical power -> armature developed power Pdev = E Ia -> output electrical power = V IL.
- Efficiency eta = output / input = (V IL) / (V IL + losses).
- Maximum efficiency occurs when variable (copper) losses equal constant losses.
**Exam tip:** Use constant losses = core + mechanical + shunt-field loss.

## Parallel operation of shunt generators
For parallel operation, terminal voltages must match (equal magnitude and polarity) and the machines should have similarly drooping load characteristics. The load sharing depends on the droop of each machine; field excitation adjustments shift the share. Circulating currents arise from unequal emfs.

## Quick self-check
1. Write the DC generator emf equation. - E = P phi N Z / (60 A).
2. What is critical field resistance? - The maximum field resistance at which a shunt generator can build up voltage at a given speed.
3. When does a DC generator reach maximum efficiency? - When variable losses equal constant losses.
