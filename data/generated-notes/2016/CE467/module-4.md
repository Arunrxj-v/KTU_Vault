# Highway Pavement Design (CE467) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Flexible pavement design methods range from empirical CBR-based procedures to mechanistic-empirical analysis. This module presents the traditional CBR method, the IRC 37 design approach, the AASHTO method and the principles of mechanistic-empirical design.

## CBR method (empirical)
The CBR method designs total pavement thickness from the subgrade CBR:
- California originally gave a design curve of thickness vs CBR; IRC revised it for Indian conditions.
- Total thickness T (mm) decreases as subgrade CBR increases; each layer's thickness depends on the CBR of the underlying layer.
- Curves are used layer by layer: the cover over the sub-base is chosen from the sub-base CBR, and so on.
- Use: simple, widely accepted, based on field performance.

Key point: the method is empirical, not stress-based, and does not account explicitly for traffic magnitude.

**Exam tip:** in the layered CBR procedure, always take the soaked CBR of each layer and read the required cover from the curve for the design traffic.

## IRC 37 (flexible pavement design)
The modern IRC 37 approach is mechanistic-empirical:
- Inputs: design traffic (msa), subgrade resilient modulus (or CBR), and layer material properties.
- Compute critical strains using layered elastic analysis.
- Check fatigue life of the bituminous layer and rutting life of the subgrade against rutting criteria.
- Choose a design that satisfies both; typical bituminous thickness for high traffic is 150-200 mm.

Key points:
- Design traffic N is computed from initial CVPD, growth rate, design life and VDF.
- A reliability-based CBR subgrade modulus is used: Mr = 17.6 (CBR)^0.64 in some formulations.

## AASHTO method (empirical)
The AASHTO 1993 equation:
**log W18 = ZR S0 + 9.36 log(SN + 1) - 0.20 + [log(ΔPSI/(4.2 - 1.5))] / [0.40 + 1094/(SN + 1)^5.19] + 2.32 log Mr - 8.07**
where SN = structural number = Σ ai Di mi (layer coefficients, thicknesses, drainage coefficients).

Key points: relies on serviceability loss (ΔPSI), reliability ZR, and subgrade Mr. The structural number concept allows layer substitution.

## Mechanistic-empirical design
Steps:
1. Select trial layer thicknesses and moduli.
2. Compute stresses/strains under the design load with elastic layer theory or FEM.
3. Predict distress using transfer functions: fatigue (Nf = f(εt)) and rutting (Nr = f(εv)).
4. Use cumulative damage (Miner's rule): D = Σ ni/Ni ≤ 1.
5. Iterate until the design life is satisfied and cost is optimised.

Key point: this approach allows new materials and traffic spectra to be handled rationally.

## Design of granular layers and drainage
- Minimum base and sub-base thicknesses are governed by construction traffic and drainage.
- Open-graded permeable bases are used where drainage is critical.
- Layer coefficients (AASHTO) rank material quality: AC ≈ 0.44, base ≈ 0.14, sub-base ≈ 0.10 (per inch).

## Quick self-check
1. What are the inputs to IRC 37 design?
   - Design traffic in msa, subgrade CBR/resilient modulus, and material properties.
2. Define structural number.
   - SN = Σ ai Di mi, a weighted sum of layer thicknesses with layer and drainage coefficients.
3. Why is the CBR method called empirical?
   - It is based on observed field performance and a load-penetration index rather than computed stresses or strains.
