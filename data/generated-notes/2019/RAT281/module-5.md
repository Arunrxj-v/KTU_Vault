# Basics Of Robotics (RAT281) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers how a robot is controlled, programmed, and applied. It moves from the control loop through programming methods to the criteria for choosing and automating a robotic workcell.

## Robot control
Control keeps the robot's actual state close to the desired state despite disturbances and model error.

- Open-loop control sends commands without feedback; closed-loop control uses sensors.
- Joint-level PID: u = K_p e + K_i ∫e dt + K_d de/dt, where e is the position error. The proportional term gives speed of response, the integral removes steady-state error, and the derivative damps overshoot.
- Computed-torque (inverse dynamics) control uses the dynamic model for high performance.
- Impedance/admittance control regulates the interaction force in contact tasks.
- Trajectory generation produces smooth position, velocity, and acceleration profiles (trapezoidal or spline) between waypoints.

**Exam tip:** Increasing K_p too far causes oscillation; the derivative term is what stabilises it.

## Programming methods
- Teach-pendant (lead-through): the operator moves the robot or jogs it to record points.
- Offline programming with simulation: workcell models allow path planning and collision checking without stopping production.
- Textual robot languages (e.g. ABB RAPID, KUKA KRL, Fanuc KAREL) support logic, I/O, and looping.
- Task-level programming specifies what to do, and the system plans how.
- Modern trends: ROS-based software, Python APIs, and learning from demonstration.

**Exam tip:** Offline programming needs accurate calibration, or the simulated path will not match the real cell.

## End-effectors and grasping
- Grippers: two-finger, multi-finger, vacuum, and magnetic.
- Grasp choice depends on object geometry, weight, and task.
- Tool changers allow one robot to perform several operations.
- Compliance (e.g. RCC) helps insertion tasks.

**Exam tip:** A vacuum gripper suits flat, non-porous objects; a parallel jaw suits regular ones.

## Industrial applications and automation
- Material handling, machine loading, welding, painting, assembly, inspection.
- Payload, reach, repeatability, cycle time, and safety determine robot selection.
- Workcell design: guarding, interlocks, conveyors, part presentation, and safety ratings (e.g. ISO 10218 principles).
- Economic justification compares cost, cycle time, quality, and flexibility with manual labour.
- Collaborative robots share space with humans through force limiting and speed monitoring.

**Exam tip:** Repeatability, not accuracy, is usually what production relies on; both should be specified.

## Ethical and societal aspects
- Job displacement and creation, need for retraining.
- Safety near people, liability, and privacy (cameras, data).
- Autonomy in defence, healthcare, and transport raises responsibility questions.
- Standards and regulation lag behind technology.

**Exam tip:** Discuss both benefits and risks with concrete examples - exams often ask for a balanced view.

## Quick self-check
1. What does the integral term of a PID controller remove? - Steady-state error.
2. What is offline programming? - Programming in a simulated model of the cell without the physical robot.
3. Which specification describes the robot's ability to return to the same position? - Repeatability.
