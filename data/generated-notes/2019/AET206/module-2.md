# Measurements and Instrumentation (AET206) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies bridge circuits to the measurement of electrical components and surveys instruments for physical parameters. It ends with data acquisition systems that bring analog measurements into the digital domain.

## Wheatstone and Kelvin bridges
- **Wheatstone bridge:** four arms R₁, R₂, R₃, R₄; balance when R₁/R₂ = R₃/R₄ (galvanometer reads zero). Used for medium resistance (1 Ω to 100 kΩ). Sensitivity improves when all arms are of the same order.
- **Kelvin double bridge:** for very low resistance (below 1 Ω); two sets of ratio arms and a yoke eliminate contact and lead resistance, which would otherwise dominate.
- Null deflection gives high accuracy because no current is drawn from the unknown at balance.

## Maxwell and Schering bridges
- **Maxwell's bridge** measures inductance: at balance L_x = R₂R₃C₄ and R_x = R₂R₃/R₄ (in the common form), using a known capacitor as the standard. It is convenient because a capacitor is a better standard than an inductor.
- **Schering bridge** measures capacitance and dissipation factor: C_x = C₁R₂/R₁, and tan δ = ωR₁C₁ (depending on the arm arrangement). It is important at high voltage because the arms can be arranged so the standard capacitor bears the voltage.
- Both are AC bridges balanced by adjusting elements until the detector (headphones or oscilloscope) shows a null.

**Exam tip:** For any bridge numerical, set the complex impedances of opposite arms in product form and equate real and imaginary parts.

## Measurement of physical parameters
- **Flow:** orifice plate, venturimeter, rotameter, turbine and electromagnetic flowmeters.
- **Displacement:** potentiometric, LVDT, capacitive and inductive types.
- **Liquid level:** float, capacitance and ultrasonic methods.
- **Humidity/moisture:** hygroscopic, capacitive and psychrometric methods.
- **Velocity:** pitot tube, anemometer.
- **Force:** strain-gauge and piezoelectric load cells.
- **Pressure:** Bourdon tube, diaphragm, strain gauge, piezoelectric.
- **Temperature:** RTD, thermistor, thermocouple, bimetallic strip.

## Data acquisition systems (DAQ)
- A DAQ system converts physical signals into digital data for processing and storage.
- Components: sensor/transducer, signal conditioning (amplification, filtering, isolation), sample-and-hold, multiplexer, analog-to-digital converter (ADC), processor, and storage/display.
- Key specifications: number of channels, sampling rate (Nyquist criterion - at least twice the highest signal frequency), resolution (bits), input range and accuracy.
- DACs perform the reverse conversion for control outputs; DAQs are used in laboratories, industrial monitoring and embedded systems.

## Quick self-check
1. When is the Kelvin bridge used? - For very low resistances, below about 1 Ω.
2. Which bridge measures inductance? - Maxwell's bridge.
3. What does the Nyquist criterion require? - A sampling rate of at least twice the highest signal frequency.
