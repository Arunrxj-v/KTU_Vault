# POWER ELECTRONICS AND DRIVES (MR404) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces electric drives - load types, torque-speed characteristics, stability - and analyses DC drives fed by choppers, controlled rectifiers and dual converters, as well as three-phase VSI-fed induction motor drives.

## Introduction to electric drives
An electric drive is an electromechanical system that converts electrical energy into mechanical motion under control. Advantages of adjustable-speed drives: energy saving, precise control, soft starting, regeneration, and better process quality. Block diagram: power source -> power electronic converter -> motor -> load, with sensors and controller.

## Load types and torque classification
- **Constant torque** - e.g. conveyors, hoists.
- **Constant power** - e.g. machine tools at high speed.
- **Fan/pump load** - torque proportional to speed squared.

Motor torque-load combination: the dynamic equation is J domega/dt = Te - TL, where J is inertia. **Steady-state stability**: the operating point is stable if a speed increase produces a torque imbalance that decelerates the drive - i.e., dTe/domega < dTL/domega at the operating point (for the motor characteristic).

## DC drives
### Chopper-fed separately excited DC motor
The speed equation is N proportional to (Va - Ia Ra)/phi. A chopper varies Va = D Vs.
- **One-quadrant** - motoring only (step-down chopper).
- **Two-quadrant** - motoring and regenerative braking (current reversible, voltage unidirectional).
- **Four-quadrant** - both voltage and current reversible, giving forward/reverse motoring and braking.

Motoring: back-emf opposes the applied voltage. Regenerative braking: the motor's emf exceeds the converter voltage so current reverses and power returns to the source. Speed-torque characteristics are nearly linear with a slope -Ra/(K phi)^2.

### Controlled rectifier fed SEDC drive
Single-phase and three-phase fully controlled converters vary the armature voltage with firing angle; continuous conduction assumed. Speed-torque characteristics shift with alpha; speed control over a wide range, with possible discontinuous conduction at light load.

### Dual converter drives
Two converters connected back-to-back allow four-quadrant operation. **Circulating-current type** has both converters conducting with a circulating current reactor, giving smooth reversal but extra losses. **Non-circulating type** enables one converter at a time, requiring current to reach zero before reversing. Static four-quadrant operation combines these with SEDC.

## Three-phase VSI-fed induction motor drives
Induction motor speed: Ns = 120 f / P, with slip s = (Ns - Nr)/Ns.
- **Stator voltage control** - torque is proportional to V^2, so speed varies with voltage but the range is limited and losses are high.
- **V/f control** - keeping V/f constant keeps the air-gap flux constant, giving torque capability across speeds; below base speed (constant torque), above base speed field weakening (constant power).
- **Speed-torque characteristics** - stable operating region; operation below and above base speed.
- **Braking** - dynamic braking (DC injection into the stator) and regenerative braking (motor above synchronous speed with inverter control).

**Exam tip:** Draw the speed-torque curves for V/f control and show the base-speed break point - constant torque below, constant power above.

## Quick self-check
1. What is the condition for steady-state stability of a drive? - The motor torque-speed curve must be steeper than the load curve at the operating point (dTe/domega < dTL/domega).
2. How does chopper control vary DC motor speed? - By varying the average armature voltage through the duty ratio.
3. Why maintain V/f constant in induction motor control? - To keep the air-gap flux constant, preserving torque capability as frequency changes.
