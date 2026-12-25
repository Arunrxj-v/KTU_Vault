# DC Machines & Transformers (PCEET303) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the construction, winding and generator operation of DC machines. It develops the emf equation, the shunt-generator build-up and characteristics, armature reaction and commutation, power flow and efficiency, and parallel operation.

## Construction and armature winding
A DC machine has a yoke, field poles with field windings, an armature core and winding, a commutator and brushes. Armature windings are lap or wave. In lap winding the end of one coil connects to the adjacent commutator segment, giving as many parallel paths as poles (A = P); it suits high current. In wave winding the coil sides progress around the armature, giving always two parallel paths (A = 2) regardless of pole number; it suits high voltage. Winding diagrams specify slots, poles, coil sides, commutator segments and the progressive simplex connection; the 12-slot, 4-pole lap and 16-slot, 6-pole wave examples follow standard pole-pitch and commutator-pitch rules.

**Exam tip:** For winding diagrams, calculate pole pitch (slots/poles), coil pitch and commutator pitch first; the diagram then follows systematically.

## DC generator: operation and emf equation
A conductor of length l moving at velocity v through flux density B induces e = Blv, and the machine emf is Eg = φNZP/(60A) = (φNZ/60)(P/A), where φ is flux per pole, Z the number of conductors, N speed in rpm, P poles and A parallel paths. For a generator Eg = V + IaRa + brush drop, with Ia = IL for a series generator and Ia = IL + Ish for a shunt generator (Ish = V/Rsh). Generators are separately excited, shunt, series or compound; each has its own steady-state equations and external characteristic.

**Exam tip:** The emf equation is the workhorse for numericals; write P/A correctly (lap A = P, wave A = 2).

## Shunt generator characteristics
On no load the shunt generator voltage builds up from residual magnetism: field current produces flux, which adds to residual flux, raising emf and field current until the magnetisation curve intersects the field-resistance line V = IshRsh. If field resistance exceeds the critical field resistance, or speed is below critical speed, build-up fails. Reversed residual magnetism or field polarity also prevents build-up. The load characteristic shows terminal voltage falling with load due to armature reaction and IaRa drop; the internal characteristic rises then falls.

**Exam tip:** The intersection of the magnetisation curve with the field-resistance line gives the no-load voltage; shifting the line shows critical resistance.

## Armature reaction, commutation and efficiency
Armature current creates a cross-magnetising mmf that distorts the main field; saturation and brush shift add a demagnetising component. Compensating windings in the pole faces cancel the armature mmf in the commutating zone, and interpoles (in the commutating axis, connected in series with the armature) provide the correct commutating emf. Commutation is the reversal of coil current during the brush short circuit; sparking occurs if it is poor.

Power flow in a generator: mechanical input minus rotational losses gives electromagnetic power; subtracting armature copper, field copper and brush loss gives output. Efficiency η = Pout/(Pout + losses), and maximum efficiency occurs when variable (copper) losses equal constant (core, friction, windage) losses. For parallel shunt generators, load sharing is set by their external characteristics, each machine taking a share determined by its droop.

**Exam tip:** The maximum-efficiency condition (copper loss = constant loss) is a frequent two-mark question.

## Quick self-check
1. How many parallel paths does a wave winding have? Two, independent of pole number.
2. What happens if field resistance exceeds critical resistance? The shunt generator fails to build up voltage.
3. When is generator efficiency maximum? When variable losses equal constant losses.
