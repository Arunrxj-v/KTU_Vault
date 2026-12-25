import json
from pathlib import Path

unit = "s439-u2"
out = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep/data/generated-answers/orchestration/out/s439-u2")
out.mkdir(parents=True, exist_ok=True)

A = []

def add(qid, md, sc):
    A.append({"question_id": qid, "answer_md": md.strip(), "self_check": sc, "references": []})

add(56465, r'''## Sensor vs Actuator

A **sensor** is a device that detects a physical quantity (temperature, pressure, position, speed, light, magnetic field, etc.) and converts it into an electrical signal that a controller can read. An **actuator** does the opposite: it converts an electrical control signal into a physical action such as motion, force, heat, or fluid flow.

| Aspect | Sensor | Actuator |
|---|---|---|
| Primary role | Measurement / information | Action / power conversion |
| Energy flow | Low-power information signal | Can deliver substantial mechanical/thermal power |
| Typical output | Voltage, current, resistance, frequency | Motion, force, torque, pressure, heat |
| Failure effect | Loss of information | Loss of physical action |
| Examples | Thermistor, RTD, LVDT, encoder, Hall sensor, pressure transducer | DC motor, stepper motor, solenoid, relay, pneumatic cylinder, heater |

### Worked example in a mechatronic system

In an automotive cooling fan control loop:

- **Sensor:** a temperature sensor (NTC thermistor or RTD) measures coolant temperature and sends a voltage to the ECU.
- **Actuator:** a DC motor (or a relay-driven fan motor) physically moves air when the ECU commands it.

The sensor closes the information path; the actuator closes the power path. A system needs both: without the sensor the controller is blind, without the actuator the controller cannot influence the process.

### Key distinction to remember

- Sensors are usually **input** devices to the controller.
- Actuators are usually **output** devices from the controller.
- Some devices (e.g., a motor used as a tachogenerator) can act as both, but in a given loop their role is defined by signal direction.
''', "Compared roles, energy flow, examples and a thermostat/fan loop example; no arithmetic involved.")

add(56466, r'''## Latching vs Pull-Type Solenoid

Both are electromagnetic linear actuators, but they differ in how the armature is held.

| Feature | Pull-type (conventional) solenoid | Latching solenoid |
|---|---|---|
| Holding force source | Continuous coil current | Permanent magnet (after pulse) |
| Power to hold position | Required continuously | Zero (bistable) |
| Default state | Spring-returned when de-energised | Stays in last commanded position |
| Electrical input | DC voltage for pull and hold | Short pulse to set, opposite pulse to reset |
| Duty cycle | Limited by coil heating | Very high / continuous holding possible |
| Force vs stroke | High initial pull, drops as gap closes | Set/reset force only; holding by magnet |
| Typical use | Valves, relays, locks, push/pull mechanisms | Latching valves, battery disconnects, energy-saving actuators |

### Pull-type solenoid

- Coil energised → magnetic field pulls the **plunger** (armature) into the coil against a return spring.
- De-energise → spring returns plunger to rest.
- Simple, cheap, fast; but holding a position continuously wastes power and heats the coil.

### Latching solenoid

- Contains a permanent magnet that holds the plunger in either the "set" or "reset" position with no coil current.
- A momentary pulse in one direction moves and latches the plunger; an opposite pulse releases and moves it back.
- Saves energy and avoids heating, but control circuit must provide bipolar pulses and the holding force depends on magnet strength and temperature.

### Selection guideline

Use a **pull-type** when motion must follow the command in real time and power is available; use a **latching** type when a state must be maintained for long periods with minimal energy.
''', "Defined both types, contrasted holding power, control input, duty cycle and applications.")

add(56467, r'''## Variable Reluctance (VR) Sensor - Construction

A VR sensor is a passive magnetic sensor used for speed/position sensing (crankshaft, camshaft, gear tooth). It needs no external supply for the sensing element itself.

### Main parts

1. **Permanent magnet** - provides the bias flux.
2. **Pole piece** (soft iron) - concentrates flux toward the target.
3. **Pickup coil** - wound on the pole piece; output terminals.
4. **Ferromagnetic target** - a toothed wheel/gear whose teeth pass the sensor tip.
5. **Housing** with adjustable air gap.

### Construction sketch (sectional view)

```
        Target wheel (toothed)
   ____| |____| |____| |____
        | |    | |    | |
        | |    | |    | |
   -----+------+--+------+-----
        |  air gap (g)     |
   +----+------------------+----+
   |   Pole piece (iron)        |
   |   +--------------------+   |
   |   |   Pickup coil      |   |
   |   +--------------------+   |
   |   Permanent magnet        |
   +---------------------------+
```

### Working principle

- As a tooth approaches the pole piece, the magnetic reluctance of the circuit decreases, so flux through the coil increases.
- As the tooth moves away (valley), reluctance increases and flux decreases.
- By Faraday's law, the changing flux induces an AC voltage in the coil:

$$e = -N \frac{d\Phi}{dt}$$

- Each tooth produces one cycle; output frequency $f = N_{teeth} \times \text{shaft speed (rev/s)}$.
- Amplitude grows with speed and with tooth height/flux swing; at very low speed the signal may be too small, so VR sensors have a minimum speed.

### Design notes

- Air gap $g$ must be small and consistent (typically 0.5-1.5 mm) for good signal.
- Shielding and twisted-pair wiring reduce EMI.
- The output is sinusoidal-ish and needs a comparator/Schmitt trigger to form a clean digital pulse.
''', "Described parts, ASCII section, Faraday equation, frequency relation and air-gap note.")

add(56468, r'''## Sensor Sensitivity and Flux Sensitivity

### Sensor sensitivity

Sensitivity is the ratio of change in output to change in input:

$$S = \frac{\Delta y}{\Delta x}$$

where $y$ is the output (voltage, current, resistance, frequency) and $x$ is the measured physical quantity.

- Units carry the meaning: a temperature sensor may have $S = 10\ \text{mV/°C}$; a pressure sensor may have $S = 2\ \text{mV/kPa}$.
- **Static sensitivity** is the slope of the calibration curve in the linear region.
- High sensitivity gives a larger signal for the same input, but it must be traded against noise, saturation and measurement range.

### Flux sensitivity

In magnetic sensors (Hall, magnetoresistive, VR), flux sensitivity is the change in output per unit change in magnetic flux (or flux density):

$$S_\Phi = \frac{\Delta V_{out}}{\Delta \Phi} \quad \text{or} \quad S_B = \frac{\Delta V_{out}}{\Delta B}$$

- For a Hall sensor: $V_H = \frac{IB}{nqt}$, so sensitivity to flux density is $\frac{I}{nqt}$ (V/T), where $I$ is bias current, $n$ carrier density, $q$ charge and $t$ thickness.
- For a VR sensor, flux sensitivity appears as the voltage amplitude per unit flux swing; taller teeth / smaller air gap increase $\Delta\Phi$ and hence the output amplitude.

### Practical points

- Sensitivity is not constant over the whole range; specify it at a stated operating point.
- Temperature drift, ageing and loading can reduce effective sensitivity.
- Calibration (gain/offset) restores the intended sensitivity in the signal-conditioning stage.
''', "Defined both sensitivities with formulas, units and examples.")

add(56469, r'''## E-Shaped vs Front-Mounted Magnetic Structure

### Front-mounted (single-pole) structure

- Magnet and coil are placed at the front, facing the target.
- Flux goes out through one pole, through the target, and returns through the housing.
- Simple and compact, but the air gap must be small and well controlled; signal amplitude falls rapidly with gap; runout/eccentricity of the target modulates the signal strongly.

### E-shaped (differential) structure

- An E-shaped (or U-shaped) ferromagnetic core carries the coil on the centre leg and a permanent magnet behind it; two outer poles face the target.
- Flux from the two outer poles passes through the target and returns through the centre leg, so the sensor responds to the *difference* in flux between the two poles.
- The centre coil detects $d(\Phi_1-\Phi_2)/dt$.

### Why the E-shaped structure is superior

1. **Larger usable air gap** - differential flux changes are less sensitive to absolute gap.
2. **Better immunity to target runout/eccentricity** - common-mode flux variations cancel.
3. **Higher signal amplitude and better signal-to-noise ratio** for the same target.
4. **Wider speed range** and more reliable zero-crossing detection.
5. **Less affected by contamination** (oil, dust) in the gap.

### Sketch (E-shaped)

```
          Target (toothed wheel)
     ____| |____  ____| |____
          | |        | |
   -------+-+--------+-+-------
   |  N pole   centre   S pole  |
   |   |        coil      |     |
   |   +--------+---------+     |
   |            magnet          |
   +----------------------------+
```

### Validation of the statement

The statement is **true for most industrial/automotive speed-sensing applications**: the E-shaped differential structure gives superior performance (signal amplitude, gap tolerance, runout immunity) compared with a front-mounted single-pole structure. The front-mounted type remains acceptable only where space/cost are critical and the gap and target geometry are tightly controlled.
''', "Compared both magnetic structures, listed E-shape advantages and validated statement.")

add(56470, r'''## Hall-Effect Sensor - Working

### Principle

When a current-carrying conductor/semiconductor is placed in a magnetic field perpendicular to the current, a voltage (Hall voltage) develops across the other pair of faces:

$$V_H = \frac{I\,B}{n\,q\,t} = R_H \frac{I\,B}{t}$$

where $I$ = bias current, $B$ = magnetic flux density, $n$ = charge-carrier density, $q$ = charge, $t$ = thickness, $R_H$ = Hall coefficient.

### Construction

- A thin Hall plate (semiconductor such as GaAs/InSb or silicon) with four contacts.
- A bias current source and a permanent magnet (or the field to be measured).
- Signal-conditioning IC (amplifier, temperature compensation, Schmitt trigger) in modern integrated sensors.

### Working

1. Bias current $I$ flows through the Hall plate.
2. An external magnetic field $B$ perpendicular to the plate deflects carriers (Lorentz force).
3. Charge accumulates on the side faces, creating $V_H$.
4. $V_H$ is proportional to $B$ (linear Hall sensor) or switches when $B$ crosses a threshold (Hall switch).

### Types and applications

- **Linear Hall sensor:** output voltage proportional to field; used for current sensing, position sensing, joystick.
- **Hall switch:** digital output; used for proximity, speed (gear tooth with magnet), brushless DC motor commutation, door/lid sensing.
- **Advantages:** solid state, no moving parts, wide temperature range, fast response.
- **Limitations:** offset/drift, sensitivity to temperature, requires bias current/power.

### Sketch

```
        B (into page)
          ↓
   I → [ Hall plate ] → V_H measured across
        top/bottom faces
```
''', "Explained Hall principle with formula, construction, types and applications.")

add(56471, r'''## Disk and Plunger Type Solenoid Actuators

### Common principle

A solenoid actuator is an electromagnet that converts electrical energy into linear (or limited rotary) mechanical motion. Current in the coil creates a magnetic field that attracts a ferromagnetic armature; a return spring restores it when de-energised.

### Plunger type

- **Armature:** cylindrical plunger that slides inside a tubular coil.
- **Motion:** axial pull (or push) over a relatively long stroke.
- **Magnetic circuit:** C-frame or tubular; flux crosses a large air gap initially, so pull force is highest near the end of stroke.
- **Characteristics:** longer stroke, moderate force, longer response time, lower duty cycle for high force.
- **Applications:** linear valves, door locks, pin pullers, clutches, linear positioners.

### Disk type

- **Armature:** a flat disk (or plate) that moves axially a short distance toward a flat pole face.
- **Motion:** short stroke, high force, fast response.
- **Magnetic circuit:** large area, small air gap → high flux density and high force; force drops quickly with gap.
- **Characteristics:** short stroke, very high force, fast, compact; poor force at larger gaps.
- **Applications:** high-speed valves, relays, latching mechanisms, fuel injectors (disk-type armature).

### Force-stroke comparison

| Parameter | Plunger type | Disk type |
|---|---|---|
| Stroke | Long (mm to cm) | Short (fraction of mm to few mm) |
| Peak force | Moderate | High |
| Response time | Slower | Fast |
| Holding force at closed gap | Moderate | Very high |
| Best for | Long travel, positioning | Fast switching, high force, short travel |

### Design considerations

- **Duty cycle:** continuous energisation needs thermal design; intermittent duty allows higher force.
- **Spring:** sets rest position and return speed; affects force available to load.
- **Coatings:** pole/armature faces are often coated to reduce residual magnetism and sticking.
- **Voltage:** inrush current is high; holding current lower (for DC) due to back-EMF? Actually for solenoid, current settles to V/R; PWM can reduce holding power.
''', "Detailed disk vs plunger construction, characteristics, table and design notes.")

add(56472, r'''## Electrical Network Equations for Linear Actuators

Consider a linear actuator modelled as a DC voice-coil / moving-coil actuator (also applicable to solenoid linear actuators in the electrical domain).

### Electrical side

The applied voltage $V(t)$ must overcome resistance, inductance and the back-EMF generated by motion:

$$V(t) = R\,i(t) + L\frac{di(t)}{dt} + K_e\,v(t)$$

where
- $R$ = coil resistance,
- $L$ = coil inductance,
- $i(t)$ = coil current,
- $K_e$ = back-EMF constant (V·s/m),
- $v(t) = \dot{x}$ = velocity of the mover.

### Mechanical side

The electromagnetic force drives the mass-spring-damper load:

$$F(t) = K_f\,i(t) = m\ddot{x} + b\dot{x} + kx + F_{load}$$

where
- $K_f$ = force constant (N/A),
- $m$ = moving mass,
- $b$ = damping,
- $k$ = spring stiffness,
- $x$ = displacement.

For an ideal actuator $K_f = K_e$ (in consistent SI units).

### Combined (Laplace) form

Taking Laplace transforms (zero initial conditions):

$$V(s) = (R + Ls)I(s) + K_e s X(s)$$
$$K_f I(s) = (ms^2 + bs + k)X(s) + F_{load}(s)$$

Eliminating $I(s)$ gives the transfer function from voltage to displacement.

### Sketch of the equivalent network

```
   V(s) ---[ R ]---[ Ls ]---+--- K_e s X(s)  (back-EMF)
                             |
                            I(s)
                             |
   Mechanical:  K_f I(s) --> [1/(ms^2+bs+k)] --> X(s)
```

### Practical notes

- At low speed the back-EMF term is small, so current is limited mainly by $R$ (high inrush).
- Inductance $L$ limits current slew rate; important for fast PWM control.
- Saturation of the magnetic circuit makes $K_f$, $K_e$ vary with current/position.
''', "Presented electrical and mechanical equations, Laplace form and equivalent network.")

add(56473, r'''## Applications of Solenoid Actuators

Solenoids are used wherever a fast, short-stroke, electrically controlled linear force is needed:

1. **Fluid control:** solenoid valves in pneumatics/hydraulics, fuel injectors, transmission control valves, irrigation valves.
2. **Automotive:** ABS solenoid valves, EGR valves, turbocharger wastegate actuators, transmission solenoids, starter solenoid.
3. **Industrial automation:** pushers, indexers, clamping, sorting, ejection in conveyors and packaging.
4. **Electrical:** relays and contactors (magnetic latching), circuit breakers.
5. **Security/access:** door locks, latches, safes, vending machines.
6. **Medical:** infusion pumps, valve control in ventilators, lab automation.
7. **HVAC:** damper actuators, refrigerant valves.
8. **Aerospace/defence:** release mechanisms, pin pullers, safety interlocks.

### Selection considerations

- Stroke and force required by the load.
- Duty cycle (continuous vs intermittent).
- Response time and life (millions of cycles).
- Environment: temperature, vibration, contamination, IP rating.
- Power supply voltage and control type (on/off vs proportional).
''', "Listed applications by domain and selection considerations.")

add(56474, r'''## Disk Rotary Actuator - Working

A disk rotary actuator (rotary solenoid) converts electrical energy into a limited angular motion using a flat disk armature.

### Construction

- Stator with coil wound on a frame.
- Flat disk armature (soft iron) with slots/teeth, mounted on a shaft.
- Return spring (torsion/linear) sets the rest position.
- End stops define the rotation angle (typically 25°-95°).

### Working

1. Coil de-energised: spring holds the disk at rest; air gap large.
2. Coil energised: magnetic field pulls the disk toward the stator pole faces; because the disk teeth are skewed relative to the poles, the attraction produces **torque** as well as axial pull.
3. The disk rotates until it hits the stop or the spring balances the magnetic torque.
4. De-energise: spring returns the disk to rest.

### Torque production (toothed disk)

- Torque arises from the tendency of the ferromagnetic teeth to align with the stator poles (minimum reluctance).
- With $N$ teeth and $P$ poles, the step/rotation angle is governed by the tooth-pole pitch difference.
- Peak torque occurs part-way through the stroke where the rate of change of inductance/flux with angle is maximum.

### Characteristics

- Fast response (ms), high torque for size, short angular travel, compact.
- Limited duty cycle at high power; heating limits continuous operation.

### Applications

- Camera shutters, optical switches, indexing mechanisms, valve actuation, paper handling, small rotary positioning.

### Sketch

```
        Stator poles
   +----+----+----+
   |    |coil|    |
   +----+----+----+
        |  |  |
        |  |  |  air gap
   +----+----+----+
   | toothed disk  |  <- rotates
   +--------------+
        shaft
```
''', "Explained construction, working, torque production, characteristics and applications.")

# Write batch
batch_name = f"{unit}-0001"
payload = {
    "batch": batch_name,
    "generated_by": "SubQ Savant 1.4 (OpenCode)",
    "subject": "MRT204",
    "answers": A
}
path = out / f"batch-{unit}-0001.json"
path.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
print("wrote", path, "entries", len(A))
