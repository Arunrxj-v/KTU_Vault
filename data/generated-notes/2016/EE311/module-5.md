# Electrical Drives & Control For Automation (EE311) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers single-phase motors (split-phase, capacitor-start, stepper and universal motors) and synchronous machines: the alternator emf equation, regulation by the emf method, synchronous-motor operation, starting methods, V curves and the synchronous condenser.

## Single-phase induction motor
A single-phase winding produces a pulsating field, which can be resolved by **double-revolving-field theory** into two equal fields rotating in opposite directions. At standstill the forward and backward torques cancel, so a single-phase induction motor has **no starting torque**; once running the forward field dominates and it accelerates the rotor.

### Split-phase motor
The main winding and an auxiliary winding (higher resistance, lower reactance) carry currents with a phase difference, producing a starting torque. A centrifugal switch disconnects the auxiliary winding at speed. Used for fans and small pumps.

### Capacitor-start motor
A capacitor in series with the auxiliary winding produces a much larger phase angle, giving high starting torque. Capacitor-start capacitor-run motors keep the capacitor connected for quieter, more efficient running. Used for compressors and pumps.

### Universal motor
A series-wound commutator motor that runs on AC or DC, with high speed and high power-to-weight ratio; used in mixers, drills and vacuum cleaners.

### Stepper motor (introduction)
Moves in discrete angular steps by energising stator phases in sequence; step angle = 360°/(steps per revolution). Detailed construction follows in Module 6.

## Synchronous machines
### Alternator emf equation
For a distributed, chorded three-phase winding with T_ph turns per phase, flux Φ per pole, frequency f:

**E = 4.44 f Φ T_ph K_d K_p volts**

where K_d is the distribution factor and K_p the pitch factor.

### Regulation by the emf method
The emf (synchronous impedance) method models the machine as a source behind synchronous impedance Z_s = R_a + jX_s, measured by the OC and SC tests. For terminal voltage V and load angle φ:

**E₀ = √[(V cosφ + I R_a)² + (V sinφ ± I X_s)²]** (+ for lagging, − for leading)

**% regulation = (E₀ − V)/V × 100**

### Synchronous motor operation
The rotor locks magnetically to the rotating field and runs exactly at synchronous speed. It is **not self-starting**: the field and rotor inertia cannot follow the field at standstill. Starting methods include damper (amortisseur) windings for induction starting, pony motors, and using the machine as an induction motor first, then exciting the field.

### V curves and synchronous condenser
The **V curves** plot armature current against field current at constant load: minimum armature current occurs at unity power factor, with lagging current for under-excitation and leading current for over-excitation. An over-excited synchronous motor on no load acts as a **synchronous condenser**, supplying leading reactive power and correcting the power factor.

**Exam tip:** In regulation numericals, note the sign convention: +IX_s for lagging loads, −IX_s for leading loads.

## Quick self-check
1. Why is a single-phase induction motor not self-starting? Equal forward and backward rotating fields give zero net torque at standstill.
2. What is a V curve? Armature current versus field current at constant load; it is minimum at unity power factor.
3. What is a synchronous condenser? An over-excited no-load synchronous motor used for power-factor correction.
