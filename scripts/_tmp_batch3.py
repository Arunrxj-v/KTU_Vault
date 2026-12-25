import json
from pathlib import Path

unit = "s439-u2"
out = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep/data/generated-answers/orchestration/out/s439-u2")

A = []
def add(qid, md, sc):
    A.append({"question_id": qid, "answer_md": md.strip(), "self_check": sc, "references": []})

add(56916, r'''## Controls in NC Machines

NC machine control is the system that reads a part program and converts it into coordinated motion and auxiliary actions.

### Types of control

1. **Open-loop control**
   - Uses stepper motors without feedback.
   - Simple and low cost; suitable for light cuts.
   - Risk of lost steps under overload; no self-correction.

2. **Closed-loop control**
   - Uses servomotors with encoders/resolvers feeding actual position back.
   - Controller compares commanded vs actual and corrects error.
   - Higher accuracy, speed and reliability; standard in CNC.

### Key control functions

- **Interpolation:** generates intermediate points for straight (linear) and curved (circular/helical) paths.
- **Position/velocity control:** PID loops for each axis.
- **Spindle control:** speed/torque and orientation.
- **Tool compensation:** radius/length offsets, wear compensation.
- **Feedrate control:** constant feed, F-codes, look-ahead to avoid jerks.
- **Auxiliary control (PLC):** spindle on/off, coolant, tool changer, doors, lubrication, safety.

### Control architecture

```
Part program -> MCU (decoder + interpolator) -> Axis controllers (PID)
                  |                              | feedback
                  +-- PLC (I/O, safety) <-------- encoders
```

### Advanced features (CNC)

- Adaptive control (optimise feed based on load).
- Error compensation (backlash, thermal, pitch).
- Multi-axis (3-5 axis) simultaneous control.
- DNC/networked program transfer.

### Significance

Control quality determines accuracy, surface finish, cycle time and safety of the machine tool.
''', "Covered open/closed loop, interpolation, PID, PLC, compensation and CNC features.")

add(56917, r'''## Linear Solenoids - Working Principle and Types

### Working principle

A linear solenoid is an electromagnet with a movable ferromagnetic plunger. When the coil is energised, magnetic flux creates an attractive force on the plunger along the coil axis; the plunger moves, doing work against a spring/load. De-energising lets the spring return it.

Force is roughly $F \propto \frac{B^2 A}{2\mu_0}$ and is highest at small air gaps; stroke is limited (typically a few mm to a few cm).

### Types

1. **Pull type:** plunger pulled into the coil (most common).
2. **Push type:** plunger pushes out via a rod/pin when energised.
3. **Tubular:** coil surrounds a tube; plunger inside; compact, good alignment.
4. **C-frame / D-frame:** open frame; easy assembly, lower cost, moderate force.
5. **Latching:** permanent magnet holds position; pulse set/reset; zero holding power.
6. **Proportional:** position feedback and PWM current give controllable force/position over the stroke.
7. **Rotary-to-linear (roller/ramp):** converts rotary motion to linear for longer strokes.

### Selection

Force vs stroke curve, duty cycle, response time, voltage, environment and life; proportional types for variable control, on/off types for switching.
''', "Explained principle, force trend and listed types with selection notes.")

add(56918, r'''## Combined/Garbled Question - Answer by Identifiable Parts

> Note: the extracted question text appears to concatenate several sub-questions. The answer below covers each identifiable part.

### Part A - Need and benefits of coating technology (solenoid poles/armatures)

Coatings (nickel, zinc, epoxy, PTFE, etc.) are applied to pole faces and armatures to:
- Prevent corrosion/oxidation in harsh environments.
- Reduce friction and wear over millions of cycles.
- Reduce residual magnetism (stiction) so release is reliable.
- Improve appearance and chemical resistance.
Benefits: longer life, consistent force, lower maintenance, reliable release.

### Part B - Solid-state sensors and their design

Solid-state sensors (Hall, magnetoresistive, piezoresistive, capacitive) use semiconductor/magnetic materials with no moving parts. Design considerations:
- Choice of material and doping for sensitivity and temperature range.
- Temperature compensation (on-chip or external) for offset/drift.
- Packaging for protection (overmould, gel) while allowing the measured quantity to reach the sensing element.
- Signal conditioning (amplification, filtering, linearisation) and calibration.
- Power supply, EMI immunity and mechanical mounting.

### Part C - Sensing wheel speed with magnetic sensors (automotive)

Use a **toothed tone wheel** on the wheel hub and a magnetic speed sensor (VR or Hall) mounted with a small air gap. As teeth pass, the sensor outputs a pulse train; frequency $f = N_{teeth} \times$ wheel rev/s gives speed. Hall sensors work down to zero speed and are preferred for ABS; VR sensors are simpler but need minimum speed. Signal conditioning (amplification, hysteresis, debouncing) and shielding are essential.

### Part D - Disk and plunger solenoid configurations (brief)

- **Disk:** flat armature, short stroke, very high force, fast; for valves/relays.
- **Plunger:** cylindrical armature, longer stroke, moderate force; for locks/linear actuators.
''', "Noted garbled extraction and answered identifiable subtopics: coatings, solid-state sensors, wheel-speed sensing, disk/plunger.")

add(56919, r'''## Combined/Garbled Question - Answer by Identifiable Parts

> Note: the extracted question text appears to concatenate several sub-questions. The answer below covers each identifiable part.

### Part A - Gasoline injectors (brief)

A gasoline injector is a solenoid-operated valve that meters and atomises fuel into the intake port or cylinder. The ECU controls pulse width (injection time), which sets fuel quantity; pressure is supplied by the fuel pump. Types: port fuel injection (PFI) and gasoline direct injection (GDI). Requirements: fast opening/closing, fine atomisation, leak-free sealing, compatibility with fuel.

### Part B - Applications of disk-type actuators

Disk-type (rotary/linear disk) actuators are used where fast, short-stroke, high-force action is needed: camera shutters, high-speed solenoid valves, relays, optical switches, indexing/paper handling, fuel injectors, safety latches.

### Part C - Cylindrical rotary actuator (construction and working, brief)

Stator coil + cylindrical rotor with skewed slots; energisation creates torque via reluctance change; spring return; used for indexing and rotary valves (see detailed answer for cylindrical actuator).

### Part D - Fluidic logic gates and flip-flop (with applications)

Fluidic gates (AND, OR, NOT, flip-flop, Schmitt trigger) use fluid jets and the Coanda effect without moving parts. A bistable flip-flop stores 1 bit and is used in counters/sequencers. Applications: machine tool control, textile looms, hazardous/explosive environments, aircraft and nuclear systems where electronics may be unsuitable.

### Part E - Solid-state sensors (construction and reliability, brief)

Solid-state sensors integrate sensing element and electronics in semiconductor packaging; reliability depends on material, temperature compensation, packaging (protection) and calibration. They offer high reliability, small size and low power.
''', "Noted garbled extraction and answered identifiable subtopics: injectors, disk actuator applications, cylindrical actuator, fluidic gates, solid-state sensors.")

add(57217, r'''## Are Sensors and Actuators the Same?

No. A **sensor** measures a physical quantity and converts it to a signal; an **actuator** converts a control signal into physical action.

Example: In a room thermostat, the **temperature sensor** measures temperature, and the **heater actuator** (relay/contactors/heating element) changes the temperature. They are complementary: the sensor provides information, the actuator applies power.
''', "Directly answered no with thermostat example.")

add(57218, r'''## Stepper Motor - Properties and Application

### Two properties

1. **Discrete angular motion:** moves in fixed steps (e.g., 1.8°/step) with precise open-loop positioning.
2. **Holding torque:** maintains position when energised without feedback; can also provide damping/braking.

### Application in mechatronic systems

Used for precise positioning without encoders: 3D printers, CNC routers, pick-and-place, camera pan/tilt, valve control, robotics joints. Chosen for simplicity and cost; for high speed/dynamic loads, servomotors are preferred.
''', "Stated two properties and application with selection note.")

add(57219, r'''## Applications of Magnetic Sensors

- Speed/position sensing (crankshaft, wheel speed/ABS, gear teeth).
- Current sensing (Hall-effect current sensors).
- Proximity/switching (door detection, motor commutation).
- Navigation (magnetometers/compass).
- Throttle/pedal position sensing.
''', "Listed applications; short answer appropriate for 3 marks.")

add(57220, r'''## Limitations of Magnetic Speed Sensor

- Sensitive to air-gap variation and target tooth geometry.
- VR type has minimum speed and low output at low speed.
- Temperature drift and EMI susceptibility.
- Affected by contamination (oil, metal debris) in the gap.
- Requires correct mounting orientation and shielding.
- Cost/complexity of signal conditioning for reliable pulses.
''', "Listed limitations of magnetic speed sensors.")

add(57221, r'''## Factors for Selecting Solenoids

- Required force and stroke.
- Duty cycle (continuous vs intermittent).
- Response time and switching frequency.
- Supply voltage/current and control type (on/off vs proportional).
- Environment (temperature, vibration, contamination, IP rating).
- Life/reliability (cycle count) and maintenance.
- Size, weight and cost.
- Return mechanism (spring) and mounting.
''', "Listed selection factors for solenoids.")

add(57222, r'''## Requirements for Selecting a Transmission Solenoid

- Compatibility with transmission fluid and temperature.
- Pressure/flow rating and orifice size.
- Response time for gear shifts.
- Force and stroke to move the valve/spool.
- Duty cycle and thermal capacity.
- Electrical interface (voltage, connector) and ECU compatibility.
- Reliability/life under vibration and contamination.
- Fail-safe behaviour and diagnostics.
''', "Listed requirements for transmission solenoid selection.")

batch_name = f"{unit}-0003"
payload = {
    "batch": batch_name,
    "generated_by": "SubQ Savant 1.4 (OpenCode)",
    "subject": "MRT204",
    "answers": A
}
path = out / f"batch-{unit}-0003.json"
path.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
print("wrote", path, "entries", len(A))
