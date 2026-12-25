# Biomedical Engineering (EC482) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces the physiological signals that biomedical instruments measure. It covers the origin of bioelectric potentials in cells, the Nernst equation for resting membrane potential, and the anatomy and electrical behaviour of the heart and circulatory system. These fundamentals explain what ECG, EEG and EMG signals actually represent.

## Bioelectric potentials in cells
Definition: Bioelectric potentials are voltage differences across cell membranes caused by unequal ion distributions.
- The cell membrane is a lipid bilayer with selective ion channels and pumps.
- Resting potential: the inside is about -70 mV relative to the outside, maintained by the Na+/K+ ATPase pump (3 Na+ out, 2 K+ in).
- Action potential: depolarisation (Na+ in), repolarisation (K+ out), then hyperpolarisation, lasting about 1 ms in neurons.
- Excitable cells (neurons, muscle, cardiac cells) propagate these changes as signals.
**Past KTU question:** Explain the generation of bioelectric potential in cells with illustration.

## Nernst equation
Definition: The equilibrium potential for a single ion across a membrane.
- E = (RT/(zF)) ln([C_out]/[C_in]), or at body temperature E is about 61.5 log10([C_out]/[C_in]) mV for a monovalent ion.
- R = 8.314 J/mol K, T = 310 K, F = 96485 C/mol, z is valency.
- Example: K+ with 5 mM out and 140 mM in gives about -90 mV; Na+ with 140 out and 12 in gives about +64 mV.
- The Goldman-Hodgkin-Katz equation combines permeabilities to give the resting membrane potential of about -70 mV.
**Past KTU question:** Nernst equation for resting membrane potential.

## Heart and circulatory system
Definition: The heart is a four-chambered muscular pump that drives blood through the circulatory system.
- Anatomy: right atrium and ventricle serve the pulmonary circuit; left atrium and ventricle serve the systemic circuit; valves enforce one-way flow.
- Electrical conduction: SA node (pacemaker) -> AV node (delay) -> bundle of His -> Purkinje fibres -> ventricular contraction.
- Cardiac cycle: atrial and ventricular systole and diastole; pressure-volume relations; heart sounds come from valve closure.
- The ECG reflects this activity: P wave (atrial depolarisation), QRS (ventricular), T wave (repolarisation).
- Circulation: arteries, capillaries (exchange) and veins; cardiac output = heart rate x stroke volume, about 5 L/min.
**Past KTU question:** Describe the working of heart and circulatory system with suitable diagrams.

## Signal sources and electrodes
Definition: The body-surface potentials that instruments record.
- Typical amplitudes: ECG about 1 mV, EEG 10-100 microV, EMG 1-10 mV, plus EOG and galvanic skin response.
- Electrode types: Ag/AgCl is common, reusable or disposable; the electrode-skin interface is modelled as a half-cell potential plus RC.
- Motion artefact and polarisation potential are major error sources.
- Typical bandwidths: ECG 0.05-150 Hz, EEG 0.5-100 Hz, EMG 20-500 Hz, which guide filter design.

## Quick self-check
1. What maintains the resting membrane potential?
   Mainly the Na+/K+ pump together with selective K+ permeability.
2. Calculate E for K+ with 4 mM outside and 140 mM inside.
   About 61.5 log10(4/140), roughly -95 mV.
3. What does the QRS complex represent?
   Ventricular depolarisation.
