# Autotronics (MRT402) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Covers electronic management of spark-ignition (SI) and compression-ignition (CI) engines: fuel metering from feedback carburettor to multi-point injection, ignition advantages, catalytic conversion, injection strategies, and Common Rail diesel injection with its components and EGR control.

## SI Engine Management

### Feedback Carburettor System
- The carburettor meters fuel by venturi depression; a lambda sensor gives feedback to an electronic controller that trims the air bleed or mixture screw through a solenoid.
- Keeps the mixture near stoichiometry for catalyst efficiency.
- Precision is limited during transients; it has been superseded by injection.

### Throttle Body Injection (TBI)
- One or two injectors sit above the throttle plate and atomise fuel into the airstream.
- Cheaper than port injection and with better mixture control than a carburettor.
- The wet manifold causes uneven distribution at low speed.

### Multi-Point Fuel Injection (MPFI)
- One injector per cylinder at the intake port; the ECU controls pulse width.
- **Air mass** is measured (MAP/MAF) and divided among cylinders; injection can be simultaneous, group or sequential.
- Advantages: precise AFR, better cold start, lower emissions, improved volumetric efficiency.

### Injection System Controls
- The ECU computes base fuel from airflow and rpm, then applies corrections for coolant temperature, throttle transient, lambda feedback and knock.
- Injector pulse width is proportional to air mass per cycle divided by injector flow rate; duty cycle = pulse width / period.

### Advantages of Electronic Ignition
- No mechanical wear of contact points; higher secondary voltage; accurate timing; knock control; better cold starting; lower maintenance.

### Three-Way Catalytic Converter
- Oxidises HC and CO and reduces NOx simultaneously near the stoichiometric mixture.
- Requires closed-loop lambda control, which windows the mixture around lambda = 1.
- Lead and sulphur poison the catalyst.

### Group and Sequential Injection
- **Simultaneous:** all injectors fire together.
- **Group (batch):** injectors fire in pairs or groups.
- **Sequential:** each injector fires just before its intake valve opens - the best transient response and emissions.

### Fuel System Components
Tank, low-pressure pump, filter, high-pressure pump where applicable, rail, pressure regulator, injectors and return line.

## CI Engine Management

### Parameters Affecting Combustion, Noise and Emissions
- Injection timing, pressure, quantity, atomisation, intake boost, EGR and compression ratio.
- Diesel knock: a long ignition delay causes a rapid pressure rise and noise.
- NOx forms in hot oxygen-rich zones; particulate matter forms in rich hot zones - the classic trade-off.

### Common Rail Fuel Injection
- A high-pressure pump feeds a common rail; the ECU commands each injector through a solenoid or piezo valve.
- Events: **pilot** (small, quiets combustion), **main** (torque), **advanced** (earlier, more NOx), **post** (late burn for soot/DPF regeneration), **retarded post** (HC for regeneration).

### Components
- **Fuel injector:** nozzle plus control valve, able to deliver several events per cycle.
- **Fuel pump:** radial-piston type, delivering up to very high rail pressure.
- **Rail pressure limiter:** releases excessive pressure to protect components.
- **Flow limiter:** isolates a leaking injector.
- **EGR valve:** recirculates exhaust gas to lower combustion temperature and NOx; electronically controlled.

## Quick self-check
1. Why is the lambda sensor essential with a three-way catalyst? - It enables closed-loop control near stoichiometry, where the catalyst converts all three pollutants.
2. What is the purpose of pilot injection? - A small early quantity reduces ignition delay, noise and NOx.
3. Group versus sequential injection? - Group fires injectors in batches; sequential fires each just before its cylinder's intake stroke.
