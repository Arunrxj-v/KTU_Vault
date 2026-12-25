# Cryogenic Engineering (ME467) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Cryogenic refrigerators produce and maintain cold temperatures without necessarily liquefying a product - they cool a load. This module classifies ideal refrigeration cycles and then describes real systems using liquids, gases and solids as working media, including regenerator-based cryocoolers and magnetic and dilution refrigerators.

## Ideal refrigeration systems
- **Ideal isothermal refrigeration:** heat Ṗ is absorbed at constant low temperature T and rejected at ambient T₀; minimum power is W = Q(T₀/T − 1), the Carnot result. This sets the theoretical limit.
- **Ideal isobaric refrigeration:** heat is absorbed at constant pressure (e.g., evaporating a cryogen at its boiling point), which is how liquid cryogen baths work in practice.

## Refrigeration using liquids as refrigerant
- **Linde-Hampson refrigerator:** a JT loop with a counterflow heat exchanger; it cools a load placed at the cold end while gas is throttled. Simple and reliable, but inefficient because the cold produced per unit flow is small.
- **Claude refrigerator:** adds an expander to produce more cooling per unit mass flow, improving efficiency. These liquid-refrigerant loops (using nitrogen, hydrogen or helium) are the classical basis of cryogenic cooling.

## Refrigeration using gases as refrigerant
- **Stirling cryocooler:** uses a compressor pistons plus displacer, a regenerator and a cold head; the cycle approximates two isothermal and two constant-volume processes. The **Philips refrigerator** is a practical Stirling machine (rhombic drive), and the **effect of regenerator effectiveness** is central: an imperfect regenerator leaves a temperature ripple and reduces the net cooling capacity, especially at very low temperature where the regenerator's heat capacity falls.
- **Gifford-McMahon (GM) refrigerator:** a compressor with rotary valves supplies and exhausts gas through a regenerator while a displacer moves, giving reliable cooling to about 4-10 K; widely used in MRI and cryopumps.
- **Pulse tube cryocooler:** like a GM machine but with no moving cold parts - a tube, orifice and reservoir replace the displacer, with phase-shifting for the gas motion; low vibration and high reliability.

## Refrigeration using solids as working media
- **Magnetic refrigerators:** based on the magnetocaloric effect - a magnetic material heats on magnetisation and cools on demagnetisation. The thermodynamic cycle has four steps: adiabatic magnetisation (T rises), isofield cooling (heat rejected), adiabatic demagnetisation (T falls, heat absorbed), isofield warming. A paramagnetic salt is used below ~1 K; the entropy-temperature diagram shows the isentropes and isofields.
- **Dilution refrigerators:** use a ³He-⁴He mixture below the phase-separation temperature (0.87 K). ³He is diluted from the concentrated phase into the dilute phase, absorbing heat in the mixing chamber; a still pumps ³He vapour and heat exchangers recover the cold. This reaches about 10 mK and is the standard for quantum-computing and low-temperature physics labs.

## Comparison
Regenerative cryocoolers (Stirling, GM, pulse tube) are compact and reliable for 4-80 K; magnetic and dilution systems reach millikelvin temperatures. The choice depends on cooling power, temperature, vibration and efficiency.

**Exam tip:** for the dilution refrigerator, sketch the mixing chamber, still and heat exchangers and explain that cooling comes from the enthalpy of mixing of ³He into ⁴He - not from evaporation.

## Quick self-check
1. What is the minimum work of an ideal refrigerator? - W = Q(T₀/T − 1), from the Carnot cycle.
2. What is the magnetocaloric effect? - A magnetic material changes temperature when magnetised or demagnetised.
3. Why does poor regenerator effectiveness reduce cooling? - It leaves a temperature imbalance that the cold gas must overcome, consuming refrigerating capacity.
