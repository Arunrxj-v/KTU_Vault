import json
from pathlib import Path

unit = "s439-u2"
out = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep/data/generated-answers/orchestration/out/s439-u2")

A = []
def add(qid, md, sc):
    A.append({"question_id": qid, "answer_md": md.strip(), "self_check": sc, "references": []})

add(56475, r'''## Cylindrical Rotary Actuator - Construction and Working

A cylindrical rotary actuator (rotary solenoid of cylindrical type) produces a limited angular displacement from an electrical input, using a cylindrical stator and a cylindrical rotor.

### Construction

1. **Stator:** laminated cylindrical housing carrying the field coil; inner surface has salient poles or helical slots.
2. **Rotor:** solid or laminated cylinder mounted on a shaft; its outer surface has helical slots/teeth (skewed) so that axial and rotary motion couple.
3. **Return mechanism:** torsion spring or spiral spring to restore rest position.
4. **End stops/bearings:** define travel angle and support the shaft.
5. **Output shaft** with key/flat for coupling.

### Neat sketch

```
        Stator (laminated cylinder)
   +----------------------------------+
   |  coil  |  pole  |  coil  | pole  |
   +--------+--------+--------+-------+
            |  air gap  |
   +--------+--------+--------+-------+
   |  skewed slots / teeth on rotor   |
   |        cylindrical rotor         |
   +----------------------------------+
              output shaft
              (spring return)
```

### Working principle

1. Coil de-energised: spring holds rotor at rest position (maximum air gap / minimum overlap).
2. Coil energised: magnetic flux crosses the air gap and attracts the rotor teeth toward the stator poles.
3. Because the rotor teeth are **skewed (helical)**, the attractive force has a tangential component, producing torque.
4. The rotor rotates through a fixed angle (commonly 45°-90°) until it hits the stop or spring torque balances magnetic torque.
5. De-energise: spring returns the rotor to rest.

### Torque production

- Torque $T = \frac{1}{2} i^2 \frac{dL}{d\theta}$, where $L$ is the inductance as a function of rotor angle.
- Maximum torque occurs where the rate of change of inductance with angle is largest.
- Number of teeth and skew angle determine step angle and torque ripple.

### Characteristics

- Larger rotation angle than disk type for a given size; smoother torque; good for indexing.
- Slower response than disk type; more complex rotor; higher cost.
- Intermittent duty; heating limits continuous operation.

### Applications

- Indexing tables, rotary valves, camera mechanisms, paper handling, small positioning drives, interlocks.
''', "Detailed cylindrical actuator construction, sketch, working, torque equation, characteristics, applications.")

add(56476, r'''## Interruptible Jet and Cone Jet Proximity Sensors

Both are fluidic (pneumatic) proximity sensors with no moving parts, suitable for harsh environments.

### Interruptible jet sensor

**Principle:** A continuous fluid jet is directed at a receiver; an object interrupting the jet changes the pressure/flow at the receiver, which is detected.

```
   Supply nozzle ----jet----> Receiver (pressure tap)
        |                        |
        |   object interrupts    |
        +---- back pressure rises
```

**Working:**
1. Compressed air issues from a nozzle toward a collector.
2. With no object, the jet reaches the collector; pressure at the sensing port is low (flow escapes).
3. An object breaks the jet; flow is blocked, pressure at the sensing port rises.
4. The pressure change actuates a pneumatic/electronic switch.

**Features:** detects opaque objects; insensitive to colour; works in dirty, wet, hot environments; limited range (a few cm).

### Cone jet proximity sensor

**Principle:** A conical (spreading) jet is directed toward a target; the target's proximity changes the back pressure in the supply/receiver.

```
        Nozzle
          \   /
           \ /
        conical jet
           |
      target (reflects jet)
           |
   back pressure ∝ 1/(distance)
```

**Working:**
1. Air exits a nozzle as a cone toward the target surface.
2. The target reflects/obstructs the jet; the closer the target, the higher the back pressure in the supply line.
3. Pressure is measured and compared with a threshold to give proximity.

**Features:** measures distance/proximity without contact; sensitive to target reflectivity/distance; used for level sensing, web break detection, part presence.

### Comparison

| Feature | Interruptible jet | Cone jet |
|---|---|---|
| Detected change | Jet broken/not | Back pressure vs distance |
| Output | Binary presence | Analog proximity/distance |
| Range | Short, fixed | Short to medium, adjustable |
| Target requirement | Opaque interrupter | Reflective/obstructing surface |
''', "Explained both fluidic sensors with sketches, working, features and comparison.")

add(56477, r'''## Fluidics and Fluidic Gates

### Definition

**Fluidics** is the technology of using fluid (usually air) jets and their interactions (entrainment, Coanda effect, wall attachment) to perform sensing, amplification, logic and control functions **without moving parts**. Devices are robust, explosion-proof and tolerant of dirt, radiation and temperature extremes.

### Two types of fluidic gates

#### 1. AND gate (jet interaction)

- Two (or more) control jets impinge on a main power jet.
- Only when **all** control jets are present does the main jet switch to the output path.
- Truth table: output = 1 only if all inputs = 1.
- Used in safety interlocks and sequencing.

Sketch:

```
   Control A ─┐
              ├──► Main jet ──► Output (only if A AND B)
   Control B ─┘
```

#### 2. Bistable flip-flop (memory element)

- A single power jet attaches to one of two walls (Coanda effect).
- A control pulse at the "set" side switches attachment to that side; it stays there until a "reset" pulse.
- Provides 1-bit memory and can be cascaded into counters/shift registers.

Sketch:

```
        set pulse        reset pulse
           │                │
   Power jet ──► [bistable] ──► Output Q / Qbar
```

### Other common fluidic elements

OR, NOT (inverter), Schmitt trigger, amplifier; combined into fluidic logic circuits for machine control.

### Applications

- Machine tool control, textile/loom control, nuclear and explosive environments, aircraft systems, fluidic computers, and as robust sensors/actuators where electronics are unsuitable.
''', "Defined fluidics and explained AND gate and bistable flip-flop with truth logic and sketches.")

add(56478, r'''## Encoders - Working and Types

An **encoder** converts mechanical position/motion into an electrical (usually digital) signal.

### Working principle (optical rotary encoder)

1. A disk with slots (code pattern) rotates with the shaft.
2. An LED shines through the slots; a photodetector converts transmitted light to electrical pulses.
3. Counting pulses gives displacement; pulse rate gives speed.
4. For direction, two channels A and B are used in **quadrature** (90° phase shift); the lead/lag between A and B indicates direction.

### Types

| Classification | Types | Notes |
|---|---|---|
| By output | Incremental, Absolute | Incremental counts pulses from a reference; absolute gives unique code per position |
| By sensing | Optical, Magnetic, Capacitive | Optical: high resolution; Magnetic: robust; Capacitive: compact |
| By motion | Rotary, Linear | Rotary for shafts; linear for slides/tables |
| By code | Binary, Gray code | Gray code changes one bit at a time (no ambiguity) |

### Incremental encoder

- Outputs A, B (and optional Z index pulse once per revolution).
- Resolution = pulses per revolution (PPR); with quadrature decoding, 4× PPR.
- Needs homing; loses position on power loss.

### Absolute encoder

- Each position has a unique multi-bit code; position known immediately on power-up.
- Single-turn or multi-turn (with gear/battery-backed counter).
- Higher cost and wiring (parallel or serial).

### Applications

- CNC/NC machine feedback, robotics, servomotors, conveyors, printers, antenna positioning, medical devices.

### Practical notes

- Resolution vs accuracy; mechanical/electrical error; temperature; vibration; proper mounting and shielding.
''', "Explained optical encoder working, quadrature, types table and applications.")

add(56479, r'''## Components of Numerical Control (NC) and Their Functions

NC is a system where machine tool motion is controlled by programmed numerical instructions.

### Main components

1. **Part program** - coded instructions (G/M codes) describing geometry, speeds, feeds, tool changes.
2. **Machine Control Unit (MCU)** - the "brain": reads program, decodes instructions, generates control signals, manages interpolators and I/O.
3. **Servo/stepper drives and motors** - execute axis motion commands; convert electrical signals to mechanical motion.
4. **Feedback devices** - encoders/resolvers/tachogenerators measure actual position/speed for closed-loop control.
5. **Machine tool** - mechanical structure, spindle, table, tool changer, coolant, etc.
6. **Input/output devices** - DNC interface, USB, Ethernet, HMI/pendant, safety switches.
7. **Auxiliary/PLC section** - controls spindle on/off, coolant, tool clamp, safety, etc.

### Functional flow

```
Part program --> MCU (decode/interpolate) --> Servo drives --> Motors --> Machine
                      ^                                          |
                      |---- feedback (encoders) ------------------+
```

### Open-loop vs closed-loop

- **Open-loop:** stepper motors without feedback; simpler, cheaper, risk of lost steps.
- **Closed-loop:** servo motors with encoders; accurate, fast, self-correcting; used in CNC.

### Significance

NC components together provide repeatability, precision, flexibility and automation; the MCU and feedback loop are the keys to accuracy.
''', "Listed NC components with functions, flow diagram and open/closed loop note.")

add(56907, r'''## Applications of Magnetic Sensors

Three (and more) common applications:

1. **Speed/position sensing:** crankshaft/camshaft position, wheel speed (ABS), gear tooth sensing.
2. **Current sensing:** Hall-effect current sensors in power electronics and battery management.
3. **Proximity/switching:** door/lid detection, brushless DC motor commutation, conveyor part detection.
4. **Navigation/compass:** magnetometers in phones, drones, vehicles.
5. **Non-contact measurement:** joystick, throttle position, pedal position.

(Magnetic sensors are chosen for non-contact operation, reliability and tolerance to dirt.)
''', "Listed at least three applications with brief context.")

add(56908, r'''## Barriers to Expanded Use of Neodymium Magnets in Automobiles

Three major barriers:

1. **Cost and supply risk:** neodymium (and dysprosium/terbium for high temperature) are expensive and supply is geographically concentrated, making prices volatile.
2. **Temperature stability:** Nd-Fe-B magnets lose coercivity at high temperature; automotive under-hood environments require heavy rare-earth additions, raising cost and reducing availability.
3. **Corrosion and manufacturing:** Nd-Fe-B is prone to oxidation/corrosion (needs coatings) and is brittle, complicating machining and assembly; eddy-current and demagnetisation concerns in high-frequency applications.

Additional concerns: recycling/end-of-life, and magnetic interference with electronics.
''', "Stated three barriers: cost/supply, temperature stability, corrosion/manufacturing.")

add(56911, r'''## PWM Voltage Source - Timing Diagram

Pulse Width Modulation (PWM) keeps frequency (period $T$) constant while varying the pulse width (duty cycle $D$).

### Timing diagram

```
Voltage
  Vmax ┤     ┌────┐         ┌────┐         ┌────┐
       │     │    │         │    │         │    │
    0  ┼─────┘    └─────────┘    └─────────┘    └────► time
       │◄─Ton─►◄──Toff──►│◄─Ton─►◄──Toff──►│
       │◄──────── T ──────►│◄──────── T ──────►│
```

### Key relations

- Period: $T = T_{on} + T_{off} = \frac{1}{f}$
- Duty cycle: $D = \frac{T_{on}}{T}$ (0 to 1, or 0-100%)
- Average voltage: $V_{avg} = D \cdot V_{max}$
- For a motor: average current/torque ∝ $D$ (with inductance smoothing).

### Notes

- **Frequency** must be high enough that the load (motor, heater, LED) cannot follow individual pulses (filtering by inertia/inductance).
- **Resolution:** number of distinct duty steps (e.g., 8/10/12-bit).
- **Dead-time** and shoot-through protection are needed in H-bridge drives.
- Applications: motor speed control, LED dimming, DC-DC converters, heating control.
''', "Drew PWM timing diagram and stated T, D, Vavg relations and notes.")

add(56914, r'''## Disk vs Cylindrical Rotary Actuators

| Feature | Disk (flat) rotary actuator | Cylindrical rotary actuator |
|---|---|---|
| Armature | Flat disk with teeth/slots | Cylindrical rotor with skewed slots |
| Rotation angle | Small (typically 25-45°) | Larger (45-90° or more) |
| Torque | Very high for size | Moderate, smoother |
| Response speed | Very fast | Slower |
| Torque ripple | Higher | Lower |
| Complexity/cost | Lower | Higher |
| Duty cycle | Intermittent, high peak | Intermittent |
| Typical use | Shutters, fast indexing, valves | Indexing tables, rotary valves, positioning |

### Disk type

- Magnetic attraction between stator poles and disk teeth produces torque via reluctance change.
- Short stroke, high force; ideal for fast, small-angle operations.

### Cylindrical type

- Skewed teeth create tangential force over a longer angle; smoother torque; better for larger indexing angles.

### Selection

Choose **disk** for speed and compact high torque; choose **cylindrical** for larger, smoother angular travel.
''', "Compared disk and cylindrical rotary actuators in table and selection notes.")

add(56915, r'''## Significance of Tachogenerators

A **tachogenerator** is a small electrical generator whose output voltage is proportional to rotational speed; it provides an analog speed feedback signal.

### Significance

1. **Closed-loop speed control:** output voltage $V = K_t \omega$ is fed back to the controller to maintain set speed despite load changes.
2. **Measurement:** simple, robust speed transducer for displays/monitoring.
3. **Stability:** improves dynamic response and reduces speed droop.
4. **Integration with NC/CNC:** spindle speed feedback for threading, tapping, constant surface speed (CSS).

### Types

- **DC tachogenerator:** commutator output; voltage ∝ speed; polarity indicates direction; ripple present.
- **AC tachogenerator (drag-cup/induction):** no commutator, lower ripple, two-phase output with 90° phase; robust.

### Equation

$$V_{out} = K_t \cdot \omega$$

where $K_t$ is the tachogenerator constant (V/(rad/s) or V/krpm).

### Limitations

- Brush/commutator wear (DC), temperature drift, ripple, limited bandwidth; largely replaced by encoder-based speed estimation in modern drives, but still used for simple robust feedback.

### Applications

- Conveyor/roller speed control, machine tools, robotics, elevators, winders.
''', "Explained tachogenerator significance, types, equation and limitations.")

batch_name = f"{unit}-0002"
payload = {
    "batch": batch_name,
    "generated_by": "SubQ Savant 1.4 (OpenCode)",
    "subject": "MRT204",
    "answers": A
}
path = out / f"batch-{unit}-0002.json"
path.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
print("wrote", path, "entries", len(A))
