# Electrical Machines & Drives (PCMRT302) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces electrical drives: the integrated systems that control electric motors. It covers their advantages and components, the dynamics of a drive, torque-speed conventions, multi-quadrant operation, load characteristics, steady-state stability and load equalisation.

## Electrical drives: advantages, parts and choice
- An **electrical drive** is a motor plus its power converter, controller and mechanical load.
- **Advantages** over prime-mover drives: wide speed and torque control, high efficiency, clean operation, reliability, easy braking and automation.
- **Parts:** electric motor, power electronic converter, controller, sensors and the mechanical load.
- **Choice of drive:** depends on load torque-speed characteristic, required speed range, duty cycle, environment, reliability, cost and power supply.
- **Status:** DC drives offer simple torque control but have brush maintenance; AC drives with inverters now dominate due to rugged induction motors and advances in power electronics.

## Dynamics of electric drives
The fundamental torque equation:
T_m - T_L = J (dω/dt) + B ω
where T_m is motor torque, T_L load torque, J the moment of inertia, B the damping coefficient and dω/dt the angular acceleration.
- If T_m > T_L the drive accelerates; if T_m < T_L it decelerates; if equal, the speed is steady.
- In terms of speed n (rpm), J(dω/dt) = (2πJ/60)(dn/dt).
- Equivalent inertia includes the motor, load and any gear-referred masses (reflected as J_load/i²).

## Speed-torque conventions and multi-quadrant operation
- Motor speed and torque each have a sign that defines the quadrant:
  - **Quadrant I:** forward motoring (positive speed, positive torque).
  - **Quadrant II:** forward braking (positive speed, negative torque).
  - **Quadrant III:** reverse motoring (negative speed, negative torque).
  - **Quadrant IV:** reverse braking (negative speed, positive torque).
- A drive capable of all four is a **four-quadrant drive**, needed for reversible rolling mills, hoists and electric vehicles.
- Braking can be regenerative (energy returned to supply), dynamic (energy dissipated in a resistor) or plugging (reverse field).

**Exam Tip:** Fix the sign convention at the start - typically positive torque drives positive speed - and the quadrant follows automatically.

## Load torque: components and classification
- The total load torque may include friction, windage, weight/unbalance torque and the torque of the driven process.
- **Constant torque** loads (conveyors, hoists): torque independent of speed; power ∝ speed.
- **Constant power** loads (machine tools, winders): T ∝ 1/n so P stays constant.
- **Fan/pump loads:** T ∝ n² and P ∝ n³ - hence the large energy savings from speed reduction.
- The load torque may be active (weight) or passive (friction), and may depend on speed, position or time.

## Steady-state stability
A drive operates stably where the motor characteristic intersects the load characteristic and a small speed disturbance produces a restoring torque:
dT_m/dn < dT_L/dn
- In the stable region the motor torque falls with speed faster than the load torque.
- Induction motors are stable on the falling part of the torque-slip curve, near rated slip.
- Unstable operation leads to speed collapse or runaway.

## Load equalisation
- Many loads (rolling mills, presses, elevators) demand highly fluctuating torque.
- A **flywheel** on the motor shaft stores kinetic energy during light load and returns it during the peak, smoothing the torque and allowing a smaller motor.
- The flywheel's stored energy is ΔE = ½ J (ω₁² - ω₂²); it reduces speed fluctuations while the motor delivers an almost constant torque.
- Load equalisation improves efficiency, reduces motor rating and smooths the supply demand.

## Quick self-check
1. Write the fundamental torque equation of a drive. - T_m - T_L = J(dω/dt) + Bω.
2. What is four-quadrant operation? - Drive operation in motoring and braking in both directions.
3. Why is a flywheel used? - To equalise fluctuating loads by storing and releasing kinetic energy.
