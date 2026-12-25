# Bio Mechatronics (MR463) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers measurement of key physiological parameters: blood pressure, blood flow (electromagnetic, ultrasonic transit-time and Doppler meters, laser Doppler) and cardiac output.

## Blood pressure measurement
- **Direct (invasive):** a catheter or cannula connected to a pressure transducer - continuous and accurate, used in surgery and ICU.
- **Indirect (non-invasive):**
  - **Auscultatory** method: an occluding cuff plus a stethoscope; Korotkoff sounds mark systolic (first sound) and diastolic (fifth sound) pressure.
  - **Oscillometric** method: the cuff pressure oscillations are measured automatically - the basis of most digital monitors.
  - **Ultrasonic** and **tonometric** methods also exist.
- **Mean arterial pressure:** MAP ≈ DP + (SP - DP)/3.
- Sources of error: cuff size, motion, heart rate, observer bias.

**Exam tip:** Differentiate the auscultatory and oscillometric methods.

## Blood flow meters: need and applications
- **Need:** diagnose circulatory/vascular disorders (stenosis, thrombosis), monitor during surgery and intensive care, measure cardiac output, and support physiological research.
- Non-invasive measurement is preferred; invasive meters are used when direct vessel access is required.

## Electromagnetic blood flowmeter
- **Principle:** Faraday's law of induction - a moving conductor in a magnetic field develops an emf: E = B l v, where B is flux density, l the electrode spacing (vessel diameter), v the mean blood velocity.
- Blood acts as the moving conductor; the vessel lies in a magnetic field with electrodes on the wall.
- **Advantages:** linear response, no occlusion, fast. **Limitations:** needs vessel exposure (invasive), sensitivity to hematocrit, requires zero adjustment.
- **Applications:** open-heart surgery, vascular surgery, experimental animal studies.

## Ultrasonic blood flowmeters
- **Transit-time principle:** pulses are sent alternately upstream and downstream; the difference in transit time is Δt ≈ 2 L v cos θ / c², so v = c² Δt /(2 L cos θ). Measures true velocity, independent of vessel diameter - used for clamped-on probes.
- **Doppler principle:** ultrasound scattered by moving red cells is frequency-shifted: fd = 2 v f0 cos θ / c. Continuous-wave Doppler gives mean velocity along the beam; pulsed Doppler gives depth discrimination.
- **Laser Doppler:** low-power laser light scattered by moving red cells gives a Doppler shift - measures microcirculatory blood flow, not absolute velocity.
- **Applications:** peripheral arterial assessment, fetal heart rate, transcranial Doppler, intraoperative flow.

**Exam tip:** Memorise the Doppler shift formula and explain each term.

## Cardiac output measurement
- **Definition:** CO = stroke volume × heart rate (L/min), typically 4-8 L/min.
- **Fick principle:** CO = oxygen consumption /(arterial - venous O2 content).
- **Indicator dilution (thermodilution):** inject a known quantity of cooled saline; CO is computed from the temperature-dilution curve.
- **Other methods:** echocardiography, Doppler, impedance cardiography.

## Quick self-check
1. What is the principle of the electromagnetic flowmeter? - Faraday induction: E = B l v, blood acting as a moving conductor.
2. Give the Doppler shift formula. - fd = 2 v f0 cos θ / c.
3. What is cardiac output? - The volume of blood pumped per minute, CO = SV × HR.
