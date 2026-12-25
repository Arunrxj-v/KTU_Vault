# Non-Destructive Testing (ME367) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers ultrasonic testing - wave propagation, probes, testing methods, instruments, calibration, scan displays and time-of-flight diffraction.

## Principles of ultrasonic testing
A transducer converts electrical pulses into high-frequency sound waves (0.5-20 MHz) that travel through the material. At an interface or defect, part of the energy is reflected back and received by the transducer, and the echo time indicates the depth.
**Wave types:** longitudinal (compression), shear/transverse, surface (Rayleigh) and plate (Lamb) waves. Longitudinal waves are used for normal beam testing; shear waves for angle beam.
**Wave parameters:** frequency f, velocity c, wavelength lambda = c/f. Velocity depends on the material and mode.
**Reflection, divergence and attenuation:** reflection depends on acoustic impedance mismatch; the beam diverges with distance (near field and far field); attenuation comes from absorption and scattering, giving the relation A = A0 e^(-alpha x).
**Mode conversion:** when a wave strikes an interface at an angle, part of the energy converts between longitudinal and shear modes.

## Testing methods
- **Contact testing:** the probe touches the surface with couplant - simple but surface-condition sensitive.
- **Immersion testing:** the part is submerged and the probe is moved at a distance - uniform coupling, good for complex shapes and scanning.
- **Normal (straight) beam testing:** detects laminations, inclusions and flat defects parallel to the surface.
- **Angle beam testing:** detects defects in welds and oriented flaws; uses Snell's law, sin(i)/c1 = sin(r)/c2.
- **Dual crystal probe:** separate transmit and receive crystals, good for near-surface defects.
- **Resonance testing:** measures thickness from resonant frequencies.
- **Through transmission technique:** a transmitter on one side and receiver on the other - defects reduce the received signal.
- **Pulse echo testing:** a single probe sends pulses and receives echoes - most common.

## Instruments, transducers and calibration
Instruments display A-scan (echo amplitude vs time), B-scan (cross-section) and C-scan (plan view). Transducers vary in frequency, size and type (contact, delay line, angle, dual crystal). **Reference blocks** with artificial defects (flat-bottom holes, side-drilled holes, notches such as V1/V2 and ASME blocks) are used for calibration and sensitivity setting. Equipment calibration checks velocity, linearity and resolution.

## Applications, advantages and limitations
**Applications:** weld inspection, casting/forging inspection, thickness measurement, corrosion mapping, rail and pipeline testing.
**Advantages:** deep penetration, detects internal flaws, only one surface needed, fast and safe, portable.
**Limitations:** operator skill required, difficult for rough or complex geometry, needs couplant, poor for coarse-grained materials, and defects parallel to the beam may be missed.

**TOFD (Time of Flight Diffraction):** two probes on opposite sides of the weld; the diffracted waves from crack tips are timed, giving accurate sizing and depth independent of echo amplitude. It is fast and good for thick sections, but has a dead zone near the surface and requires skilled interpretation.
**Exam tip:** A-scan shows amplitude vs time for one line; B-scan is a cross-sectional image; C-scan is a top view.

## Quick self-check
1. State the relation between wavelength, frequency and velocity.
   - lambda = c/f.
2. Which technique is most common in UT?
   - Pulse echo testing.
3. What is TOFD used for?
   - Accurate sizing and depth measurement of defects by diffracted waves.
