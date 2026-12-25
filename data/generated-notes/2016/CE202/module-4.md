# Structural Analysis-I (CE202) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats three-hinged arches, the action of an arch, influence lines for reactions, shear force and bending moment, moving loads (UDL shorter and longer than the span) and trains of concentrated moving loads.

## Three Hinged Arches (Horizontal Thrust)
- A three-hinged arch has hinges at both supports and at the crown: four reaction components with three equilibrium equations plus the crown-hinge condition $M_C = 0$.
- Support reactions: vertical reactions equal those of a simple beam over the same span, plus equal and opposite horizontal thrust $H$ at the supports.
- For supports at the same level:
$$H = \frac{M_C}{h},$$
where $M_C$ is the bending moment at the crown computed as for a simple beam and $h$ is the rise.
- For supports at different levels the thrust includes the term from the support-level difference: $H = M_C/(h)$ with $M_C$ taken about the crown from one side.
- For a parabolic arch under UDL, $H = wl^2/(8h)$ and the bending moment is zero everywhere.

## Normal Thrust and Radial Shear in Arches
At a section whose tangent makes angle $\theta$ with the horizontal:
- **Radial shear:** $S = V\cos\theta - H\sin\theta$ (net vertical shear $V$ and thrust $H$ resolved perpendicular to the tangent).
- **Normal thrust:** $N = H\cos\theta + V\sin\theta$.
- At the crown ($\theta = 0$): $S = V$, $N = H$.
- The arch is in compression for gravity loads; the signs follow from the chosen convention - state it.

## Action of an Arch (Eddy's Theorem)
- Eddy's theorem: the bending moment at any section of a three-hinged arch (or rib) is zero when the arch axis coincides with the funicular polygon of the applied load.
- Corollary: a parabolic three-hinged arch under a UDL has zero bending moment at every section - it carries load purely in compression.
- This explains the efficiency of arches: load is transferred mainly as thrust, not bending.

## Influence Lines for Reaction, SF and BM
- An influence line shows the value of a function (reaction, shear, moment) at a fixed section due to a unit load at a variable position.
- For determinate beams and arches the influence lines are straight-line segments: reaction at A is a triangle with ordinate 1 at A and 0 at B.
- Shear influence line at a section: +1 just left to -1 just right (with support ordinates), with a jump at the section.
- BM influence line at section: triangular peak of ordinate $ab/l$ at the section.
- For three-hinged arches, the horizontal thrust influence line follows $H = M_C/h$.
- Müller-Breslau's principle gives the qualitative shape for indeterminate structures.

## Moving Loads (UDL Shorter & Longer than Span)
- **UDL shorter than span:** place the load over the region where the influence line is positive (or negative) to maximise that function; maximum BM at a section occurs with the section at the middle of the loaded length.
- **UDL longer than span:** for maximum BM at a section, load the whole span; for shear, load up to the section on the appropriate side.
- Maximum ordinate of the influence line × intensity of load gives the extreme value.
- Reaction extremes follow from loading the corresponding triangle.

## Multiple Concentrated Moving Loads
- To maximise BM at a section under a train of loads, place one wheel at the section and check each candidate wheel: the maximum occurs when the average load on either side of the section is comparable (the "average load" criterion).
- For shear, place the load train just to one side of the section and compute the sum of ($P \times$ ordinate) for all wheels on the span.
- Tabulate wheel positions - the trial-and-error comparison of adjacent positions is the standard exam procedure.

**Exam tip:** Three-hinged arch thrust $H = M_C/h$ and the zero-BM property of a parabolic arch under UDL are guaranteed favourites; draw the influence line and mark ordinates before computing extremes.

## Quick self-check
1. What is the horizontal thrust of a three-hinged arch? - $H = M_C/h$.
2. Where is the max BM under a single concentrated load on a simply supported beam? - Under the load when it is at the section concerned; influence line peak.
3. Write the normal thrust at a section with tangent angle $\theta$. - $N = H\cos\theta + V\sin\theta$.

