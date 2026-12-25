# DC MACHINES & TRANSFORMERS (EE205) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the construction and winding of DC machines and the operation of DC generators. It develops the EMF equation, generator classification and steady-state equations, shunt-generator voltage build-up and load characteristics, armature reaction and commutation, power flow and efficiency, and parallel operation.

## Construction and armature winding
A DC machine has stator field poles and a rotor (armature) carrying the winding, commutator and brushes.
- Armature windings are closed coils connected to commutator segments; **lap** winding has parallel paths equal to the number of poles (A = P), while **wave** winding has two parallel paths (A = 2).
- Simplex progressive windings advance by a fixed number of slots per coil.
- Lap windings suit high-current, low-voltage machines; wave windings suit low-current, high-voltage machines.
**Exam tip:** Winding diagrams are specified as "not for evaluation" - focus on definitions, advantages and the parallel-path count.

## DC generator principle and EMF equation
A conductor moving in a magnetic field induces an alternating EMF that the commutator rectifies into DC at the brushes.
- Generated EMF: E = φZNP/(60A), with φ flux per pole, Z armature conductors, N speed in rpm, P poles and A parallel paths.
- For lap winding A = P, so E = φZN/60; for wave winding A = 2.
- E is proportional to flux and speed.
**Exam tip:** Check the value of A for the winding before substituting - it is the usual source of numerical error.

## Classification and steady-state equations
DC generators are classified as separately excited, shunt, series and compound.
- Generator EMF equation: E = V + IaRa + Vbrush (brush drop often neglected).
- For a shunt generator Ia = IL + Ish, with Ish = V/Rsh.
- In a series generator Ia = IL and the field carries the load current; compound machines combine both fields.
**Exam tip:** Use KCL at the armature terminal to decide whether field current adds to or subtracts from load current.

## Shunt generator characteristics and voltage build-up
- No-load (open-circuit) characteristic: E versus field current at constant speed.
- Voltage builds up from residual magnetism, requiring (i) residual flux, (ii) a field winding oriented to aid it, and (iii) field-circuit resistance below the **critical field resistance**.
- **Critical speed** is the speed below which a shunt generator cannot build up voltage.
- Load characteristic: terminal voltage falls with load current due to armature reaction and the IaRa drop.
**Exam tip:** The no-load voltage is set by the intersection of the field-resistance line and the magnetisation curve.

## Armature reaction, compensating winding, interpoles and commutation
- Armature reaction is the distortion of the main field by armature MMF; it has a **cross-magnetising** component (shifts the magnetic neutral axis) and a **demagnetising** component (weakens the field).
- Compensating windings in the pole faces oppose the armature MMF under load.
- Interpoles (commutating poles) supply extra MMF in the interpolar region to neutralise reactance voltage and improve commutation.
- Commutation is the reversal of coil current while the brushes short two segments; poor commutation causes sparking.
**Exam tip:** Distinguishing cross-magnetising from demagnetising effects is a standard short-answer question.

## Power flow, losses, efficiency and parallel operation
- Power flow: mechanical input → iron, friction and windage losses → developed power EIa → copper and field losses → electrical output VIL.
- Efficiency η = output/(output + losses); maximum efficiency occurs when variable copper losses equal constant losses.
- Parallel operation requires correct polarity and equal terminal voltage; load sharing follows the external characteristics and is adjusted by field excitation.
**Exam tip:** State the maximum-efficiency condition Pi = Pcu before starting a numerical solution.

## Quick self-check
1. What is the generated EMF of a lap-wound DC generator? - E = φZN/60, since A = P.
2. Which conditions are needed for a shunt generator to build up voltage? - Residual magnetism, an aiding field winding and field resistance below the critical value.
3. When does a DC generator reach maximum efficiency? - When variable copper loss equals constant loss.
