# Non-Destructive Testing (ME367) - Module 6
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers eddy current testing - its principle and physics, impedance-plane interpretation, penetration depth and the applications of the method.

## Principle of eddy current testing
An alternating current in a coil creates a changing magnetic field. When the coil is brought near a conductive material, the field induces eddy currents in the material. These eddy currents create their own magnetic field that opposes the coil field, changing the coil's impedance. Defects, conductivity changes, permeability changes, lift-off and geometry all alter the eddy current flow and therefore the measured impedance.

## Physics aspects
- **Conductivity:** the ability of the material to carry current - eddy currents are stronger in good conductors.
- **Permeability:** magnetic materials concentrate flux, strongly affecting the coil impedance (ferromagnetic materials need special treatment).
- **Resistivity:** reciprocal of conductivity.
- **Inductance:** the property of the coil to oppose current change.
- **Inductive reactance:** X = 2 pi f L.
- **Impedance:** Z = R + jX, the combined resistance and reactance of the coil.

## Field factor and effects
- **Lift-off:** the distance between the coil and the surface; increasing lift-off reduces coupling and changes both magnitude and phase.
- **Edge effect:** the impedance changes near the edges of the part because the eddy current path is constrained.
- **End effect:** a variation near the end of a component.
- **Fill factor:** the ratio of coil to part area; better fill factor gives better coupling (for encircling coils).

## Impedance plane diagram
Plotting the coil impedance (normalised) as a locus on a complex plane shows how different variables (conductivity, lift-off, defects, permeability) move the operating point in different directions and phases. By choosing the operating frequency and phase setting, lift-off effects can be suppressed and defects isolated - the basis of phase analysis.

## Depth of penetration
The eddy current density decays exponentially with depth:
J = J0 e^(-z/delta)
where the standard depth of penetration is
delta = 1 / sqrt(pi f mu sigma)
with f in Hz, mu the permeability and sigma the conductivity.
Higher frequency, higher permeability or higher conductivity all reduce penetration depth. The useful penetration is about three standard depths; normally only surface and near-surface defects are detected. Lowering frequency increases penetration at the cost of sensitivity.

## Equipment and accessories
Coil probes (absolute, differential, encircling), probe cables, instrument with display, reference standards, and phase/amplitude analyzers.

## Applications
- Conductivity measurement (sorting alloys, heat-treatment verification).
- Hardness measurement (related to conductivity/permeability changes).
- Defect detection (cracks, corrosion, fatigue cracks in holes).
- Coating thickness measurement (lift-off calibration).
- Tube inspection with encircling or internal coils.

## Advantages and limitations
**Advantages:** non-contact, fast, sensitive to surface defects, no couplant, single-sided access, automated scanning possible.
**Limitations:** only conductive materials, shallow penetration, influenced by lift-off/permeability/geometry, needs reference standards, and complex signals require trained interpretation.

**Exam tip:** Know the penetration formula and the fact that eddy currents are limited to the surface region.

## Quick self-check
1. What induces eddy currents in the workpiece?
   - An alternating magnetic field from an excited coil.
2. How does frequency affect penetration depth?
   - Higher frequency gives shallower penetration; lower frequency penetrates deeper.
3. Why is lift-off compensation needed?
   - Gap variation changes impedance and can mask defect signals.
