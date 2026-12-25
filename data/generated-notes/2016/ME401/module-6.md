# Design Of Machine Elements-I (ME401) - Module 6
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Shafts transmit power and locate rotating parts, while couplings join shafts. This module covers shaft materials and design considerations, strength and rigidity design, critical speed, fatigue, and the design of couplings with keys and pins.

## Shafting
- Material: carbon steels such as 40C8 and 45C8, and alloy steels for high strength or large sections.
- Design considerations: transmitted torque, bending from gears, belts and pulleys, axial loads, keyways and shoulders, fillets, bearing locations and assembly.
- Causes of failure: fatigue at stress concentrations, excessive deflection, and resonant vibration near the critical speed.
- Design based on strength:
  - Pure torsion: τ = 16T/(πd³).
  - Combined bending and torsion: equivalent torque Te = sqrt(M² + T²) (maximum shear theory) or equivalent moment Me = 0.5(M + sqrt(M² + T²)).
- Design based on rigidity: torsional deflection θ = 584 T l/(G d⁴) degrees (T in N·mm), and lateral deflection limits for gears and bearings.
- Critical speed: Nc = 60/(2π)·sqrt(g/δ), where δ is the static deflection; operate well away from it.
- Static and fatigue loads, repeated loading and reversed bending: use a fatigue factor and stress concentration factors for fillets and keyways.
- Equivalent stress (maximum shear theory): σe = sqrt(σb² + 4τ²) with τ = 16T/(πd³) and σb = 32M/(πd³).
- A keyway reduces shaft strength; increase the diameter by roughly 10–15% locally or account for Kt.
**Exam tip:** For a shaft carrying both bending and torsion, compute the equivalent torque or moment, then size the diameter.

## Design of couplings
- Selection depends on torque, speed, misalignment, shock, environment and space.
- Classification: rigid couplings (muff, flange, clamp) transmit torque without allowing misalignment; flexible couplings (Oldham, universal joint, bush-pin) accommodate misalignment and shock.
- Design of keys: shear τ = 2T/(d b l); crushing σ = 4T/(d h l), where b is width, h height and l length.
- Design of pins: shear τ = 4T/(π d² n D) for n pins on pitch diameter D.
- Flange coupling bolts transmit torque by shear at the bolt circle: T = n · (π d²/4) · τ · D/2.
- Keys should be designed for both shear and crushing, and the key material should be weaker than the shaft so it fails first.

## Quick self-check
1. Give the equivalent torque formula. → Te = sqrt(M² + T²).
2. How is critical speed related to static deflection? → Nc = 60/(2π)·sqrt(g/δ), so larger deflection gives lower critical speed.
3. Which stress acts in a key? → Shear and crushing (bearing) stress.
