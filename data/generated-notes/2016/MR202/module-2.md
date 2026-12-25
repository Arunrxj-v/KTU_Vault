# Sensors And Actuators(Mc) (MR202) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Pneumatics uses compressed air for actuation and control. This module covers compressors, air treatment, pneumatic valves and logic, the flapper nozzle, and fluidic sensors based on the Coanda effect.

## Compressors
A compressor raises air pressure. In a multi-stage compressor, air is compressed in several stages with intercoolers between them to reduce temperature and improve efficiency; parts include inlet filter, cylinders, pistons, connecting rod, intercooler, aftercooler and receiver.

Dynamic compressors include centrifugal (radial) and axial types. A rotating impeller accelerates air outward and a diffuser converts velocity to pressure. In an axial compressor, air flows parallel to the axis through rotating and stationary blade rows. Applications: pneumatic systems, gas turbines, supercharging.

**Past KTU question:** Draw a multi-stage air compressor and mark its parts; discuss the types of dynamic compressors and list applications.

## Air treatment
Air from the compressor carries moisture, dirt and oil. A pneumatic system typically has a filter-regulator-lubricator (FRL) unit:
1. Filter: removes dust and water by cyclone action and a wire mesh element.
2. Regulator: sets the working pressure with a diaphragm and a relief path.
3. Lubricator: adds oil mist for moving parts.

Air dryers and drains remove condensate.

**Past KTU question:** Explain the component parts of a pneumatic system; judge the air treatment process in a pneumatic system.

## Pneumatic valves and symbols
- 4/2 poppet valve: four ports, two positions, seated elements.
- Pilot-operated valve: a small pilot pressure moves the main spool.
- Pressure relief valve and pressure regulator symbols.
- Shuttle valve: OR function; two inputs, one output.
- Check valve: one-way flow.

**Past KTU question:** Sketch the graphical representation of a 4/2 poppet valve and a pilot operated valve; draw the symbol of pressure relief valve, 4/2 valve, check valve, 3/2 poppet valve.

## Fluidic logic
Fluidic logic uses air streams instead of moving parts. Gates include:
- OR: a jet in either input reaches the output (shuttle valve).
- AND: two jets meet and only the combined flow exits.
- NOT: the control jet deflects the supply away from the output.
- Bistable flip-flop: remembers the last input.
- NOR and EXOR: built from combinations of the above.

Truth tables: AND gives 1 only for 1,1; OR gives 1 for 1,0, 0,1 and 1,1; EXOR gives 1 when inputs differ; NOR is the inverse of OR.

**Past KTU question:** Describe the different fluidic logic gates; what do bistable flip-flops, AND, NOR and EXOR gates mean? Explain with truth tables.

## Coanda effect and flapper nozzle
The Coanda effect is the tendency of a jet to follow a nearby curved surface because of low pressure on the side it attaches to. It is used in fluidic amplifiers, fluidic sensors and helicopter NOTAR anti-torque systems.

**Past KTU question:** How does the Coanda effect apply to helicopters? Explain the Coanda effect phenomenon.

In a flapper nozzle, a supply passes through a fixed restrictor and escapes through a nozzle, controlled by the gap between the flapper and nozzle. Small gap: back pressure rises; large gap: back pressure falls. It converts a tiny displacement into a pressure signal. A pneumatic relay or a servo valve linearises and amplifies the output.

**Past KTU question:** Explain the working of the flapper nozzle; identify the device which linearises the flapper nozzle and explain how.

## Sensors
- Backpressure sensor: an object near the nozzle restricts escape and raises pressure.
- Cone-jet proximity sensor: a jet from a cone-shaped nozzle is deflected when an object approaches; detects presence over a short range.
- Interruptible jet sensor: a jet aimed at a receiver is cut when the object interrupts it.
- Volume booster: uses a small pressure signal to control a larger flow; useful where a large cylinder must respond quickly.

**Past KTU question:** Investigate backpressure sensor; investigate cone jet proximity sensor; explain the working of the interruptible jet sensor; explain volume booster and judge its role in real-time applications.

## Quick self-check
1. What is the function of an FRL unit? - Filters, regulates and lubricates the air.
2. Which gate gives an output only when both inputs are present? - AND.
3. What does a flapper nozzle measure? - Small displacement as a back-pressure change.
