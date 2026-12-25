# Electric Drives And Control (RAT304) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 3 applies the devices from Module 2 to DC motor drives: starting, speed control, converters and choppers. It also covers four-quadrant operation and braking, which decide how a drive accelerates, reverses and regenerates.

## DC motor fundamentals

For a separately excited DC motor, back emf Eb = kφω and torque T = kφIa. Armature circuit: V = Eb + IaRa. Hence speed ω = (V − IaRa)/(kφ).

**Past KTU question:** Explain the significance of back emf in a DC motor.

Back emf opposes the supply voltage and limits the armature current; it is proportional to speed. At start ω = 0, so Eb = 0 and current is limited only by Ra, which is why a starter is needed. Back emf also makes the motor self-regulating: if load increases, speed falls, Eb falls, Ia rises and torque increases.

## Starting

**Past KTU question:** List the starting methods of DC motors.

- Direct-on-line starting (small motors only).
- Armature resistance starter (3-point, 4-point starter).
- Reduced-voltage starting.
- Field control for separately excited motors (weaken the field).

**Past KTU question:** Explain the working of a 4-point starter used in a DC motor.

A 4-point starter has terminals L (line), A (armature), F (field) and Z (field supply). The handle connects the supply to the armature through graded resistance that is cut out as the handle moves. A no-volt release coil holds the handle when the supply is on, and a no-load release (field) coil prevents the handle from being held if the field circuit opens. The extra point keeps the field circuit independent of the armature resistance, so the field is never weakened during starting.

## Speed control

**Past KTU question:** Describe the armature control method for speed control of DC motors.

Armature control varies the armature voltage Va while the field is constant. Speed is roughly proportional to Va, so speeds below rated are obtained; torque capability remains constant, but efficiency drops because of the voltage-controller losses. Ward-Leonard systems and modern chopper/rectifier drives use this method.

Field control weakens the flux and gives speeds above rated, at constant power. Chopper control of a DC motor uses PWM to vary the average armature voltage.

## Choppers

A chopper is a DC-to-DC converter: a switch plus a freewheeling diode. In the step-down (buck) mode, Vo = D·Vs, where D is the duty ratio. In the step-up (boost) mode, Vo = Vs/(1 − D).

**Past KTU question:** Explain the step-up mode operation of a chopper.

When the switch is on, the inductor stores energy and the diode blocks; when the switch is off, the inductor voltage adds to the source and the diode conducts to the load, giving an output higher than the input.

**Past KTU question:** Explain with diagrams and graphs the class E chopper.

A class E chopper has four switches in a bridge, giving four-quadrant operation: forward motoring (Q1), forward braking (Q2), reverse motoring (Q3) and reverse braking (Q4). It can reverse the armature voltage and current, so it controls direction and regenerative braking.

**Past KTU question:** Describe the four-quadrant operation of a chopper.

Quadrant I: voltage and current positive (motoring forward). Quadrant II: voltage positive, current negative (forward braking). Quadrant III: both negative (reverse motoring). Quadrant IV: voltage negative, current positive (reverse braking). Regenerative braking returns energy to the source.

**Past KTU question:** Write a short note on regenerative braking control of choppers.

During braking, the motor acts as a generator. The chopper raises the back emf above the source voltage (or reverses the current path) so that energy flows back into the battery or DC link. Duty ratio controls the braking torque.

## Converters

**Past KTU question:** With suitable diagrams, explain the operation of a single-phase full converter with RL load.

Two pairs of thyristors conduct in alternate half cycles. For continuous conduction, the average output voltage is Vo = (2Vm/π)cosα. With inductive load the current continues after the voltage reverses, so during part of each half cycle the converter delivers negative power.

**Past KTU question:** Explain the inverter mode of operation of a single-phase fully controlled converter drive.

When the motor back emf is negative relative to the converter's average voltage, or when α > 90°, the current stays in the same direction while power flows back into the AC supply. The motor regenerates and the converter works as an inverter.

**Past KTU question:** With the diagram, describe the 3-phase controlled rectifier.

A three-phase fully controlled bridge has six thyristors; the average voltage is Vo = (3Vm/π)cosα for continuous conduction, with a 60° conduction sequence. It gives lower ripple than single-phase converters and is used for high-power DC drives.

## Quick self-check

1. Why is a starter needed for a DC motor? Answer: at start back emf is zero, so armature current would be excessive.
2. Duty ratio of a buck chopper with 200 V input and 80 V output? Answer: D = 0.4.
3. Which quadrant is forward regenerative braking? Answer: quadrant II.
