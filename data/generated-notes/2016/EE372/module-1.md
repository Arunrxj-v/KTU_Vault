# Biomedical Instrumentation (EE372) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Biomedical instrumentation measures the physiological state of the human body with electronic systems. This module covers the man-instrument system, bio signals, the physiology needed to understand them, and the effects of electric current on the body.

## The man-instrument system

A biomedical instrument system typically has five blocks:

- **Subject/stimulus source:** the patient and, if needed, a stimulus (light, pressure, electric pulse).
- **Transducer:** converts a physiological variable (pressure, potential, temperature) into an electrical signal.
- **Signal conditioning:** amplification, filtering, and impedance matching - bio signals are small (µV-mV) and noisy.
- **Display/recording:** oscilloscope, chart recorder, or digital display.
- **Control and calibration:** feedback, zero-setting and known reference signal for accuracy.

**Past KTU question:** With the help of a neat block diagram, write how a man-instrument system works.

**Exam tip:** Draw the blocks in order and label one example of each - that is usually enough for the diagram marks.

## Bio signals

Bio signals are electrical or non-electrical signals produced by living tissue that carry information about its state.

- **Electrical:** ECG (heart), EEG (brain), EMG (muscle), EOG (eye), ERG (retina).
- **Non-electrical:** blood pressure, temperature, respiration rate, blood flow, oxygen saturation.
- Characteristics: low amplitude, low frequency content, baseline drift and susceptibility to power-line interference.

**Past KTU question:** What are bio signals? Give specific examples.

## Physiology essentials: nervous system and heart

The nervous system is divided into the central nervous system (brain and spinal cord) and the peripheral nervous system (somatic and autonomic). Neurons transmit information as action potentials - depolarisation and repolarisation of the cell membrane.

The heart's conduction pathway: SA node (natural pacemaker) → AV node (delay) → bundle of His → left and right bundle branches → Purkinje fibres. The SA node initiates the impulse; the AV node delays it so atria can empty; the Purkinje network causes ventricular contraction.

**Past KTU question:** Explain about anatomy of human nervous system; explain electro conduction pathway of heart.

## Physiological effects of electric current

The effect depends on current magnitude, frequency, path and duration:

- 1 mA: threshold of perception.
- 10-20 mA: tetanic muscle contraction - "let-go" threshold is exceeded, which is what makes 50/60 Hz so dangerous.
- 100 mA: ventricular fibrillation, often fatal.
- Higher currents cause burns and tissue damage.
- High-frequency current (e.g. diathermy) does not stimulate muscle or nerve as strongly, which is why it can be used therapeutically.

**Past KTU question:** List out various physiological effects of electric current.

## Quick self-check

1. Name the blocks of a man-instrument system. - Transducer, signal conditioning, display, control/calibration, subject.
2. Which node is the heart's natural pacemaker? - SA node.
3. What current level causes ventricular fibrillation? - Order of 100 mA.
