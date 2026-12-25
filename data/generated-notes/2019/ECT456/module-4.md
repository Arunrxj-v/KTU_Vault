# Speech and Audio Processing (ECT456) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the signal-processing models of audio perception: the anatomy of the hearing system and the basilar membrane, auditory filter banks and critical bands, the absolute threshold of hearing, simultaneous and temporal masking, and models of speech perception.

## Anatomy of the hearing system and the basilar membrane
- The outer ear (pinna and ear canal) shapes the spectrum and localises sound; the middle ear (tympanic membrane and ossicles) matches the impedance between air and the cochlear fluid.
- The cochlea is a fluid-filled spiral; the basilar membrane is stiffer and narrower at the base than at the apex.
- Because of this gradient, high frequencies excite the base and low frequencies the apex - a tonotopic organisation.
- Hair cells transduce basilar-membrane motion into neural spikes that travel along the auditory nerve.
- The basilar membrane behaves as a bank of overlapping band-pass filters with a sharp tip and a long low-frequency tail.

**Exam tip:** Explain why high frequencies are sensed at the base of the cochlea - the membrane's stiffness and width change along its length.

## Auditory filter banks and critical bands
- **Auditory filters:** gammatone filters approximate the basilar-membrane response; the bandwidth grows with centre frequency, with the ERB ≈ 24.7·(4.37·f_kHz + 1) Hz.
- **Critical bands (Bark scale):** frequencies inside one band interact strongly - masking spreads mainly within a critical band.
- **Absolute threshold of hearing:** the minimum audible level versus frequency; the curve has its minimum around 3-4 kHz because the ear canal resonates there.

## Masking
- **Simultaneous (frequency) masking:** a strong tone raises the threshold for nearby tones; the upward spread of masking is greater than the downward spread.
- **Temporal masking:** pre-masking (just before the masker) and post-masking (after it, lasting much longer).
- Masking curves are the foundation of perceptual audio coders (MP3, AAC), which discard components that are masked.

## Models of speech perception
- **Motor theory** (Liberman): listeners perceive speech by reference to the articulatory gestures that produced it.
- **Auditory/direct realist accounts:** perception is based on the acoustic signal itself.
- **Analysis-by-synthesis:** the listener matches the input against internal generative models.
- **Categorical perception:** continuous acoustic variation (e.g. voice-onset time in /ba/-/pa/) is perceived as discrete phoneme categories.
- Computational models such as TRACE, the cohort model and connectionist networks implement these ideas.

## Quick self-check
1. What is tonotopy? - The mapping of frequency to position along the basilar membrane (and in the auditory pathway).
2. What is the difference between simultaneous and temporal masking? - Simultaneous masking acts within the same time frame; temporal masking acts before and after the masker.
3. What is categorical perception? - Continuous acoustic input perceived as discrete phoneme categories.
