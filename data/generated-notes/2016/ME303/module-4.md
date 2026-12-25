# Machine Tools And Digital Manufacturing (ME303) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers milling, the most versatile machining process after turning: machine types, milling cutters, cutting forces, up and down milling, machining time and indexing methods.

## Milling machines
**Definition:** a milling machine removes material with a multi-tooth rotating cutter while the work is fed against it.

- **Types:** horizontal (plain), vertical, universal, ram-type, bed-type, knee-and-column, machining centre.
- **Principal parts:** base, column, knee, saddle, table, spindle, arbor and overarm (horizontal).
- **Milling mechanism:** the cutter rotates; the table feeds in longitudinal, cross and vertical directions. The universal table can swivel for helical milling.
- **Workholding:** machine vice, clamps, angle plate, V-block, indexing head, rotary table.
- **Attachments:** vertical milling head, slotting attachment, universal dividing head, rotary table.

## Milling cutters
- **Types:** plain/slab, side, face, end, slot, slitting saw, fly cutter, form and gear cutters, shell and inserted-tooth cutters.
- **Elements of a plain milling cutter:** teeth, flutes, land, relief, rake angle, helix angle, width and bore.
- **Nomenclature:** cutter diameter, number of teeth, rake and clearance angles.
- **Cutter materials:** HSS, carbide, ceramics, CBN and diamond inserts.

## Cutting forces and operations
- **Cutting forces in milling:** tangential force \(F_t\), radial force \(F_r\), axial force \(F_a\); specific cutting pressure and chip thickness vary with the tooth engagement, so average power is used.
- **Up (conventional) milling:** the cutter rotates against the feed; chip thickness grows from zero - better surface finish, tendency to lift the work.
- **Down (climb) milling:** the cutter rotates with the feed; chip thickness starts at maximum - better for slender parts but needs backlash-free feed.
- **Face milling:** the cutter axis is perpendicular to the surface - flat surfaces, good finish.

## Machining time
For a slab with length \(L\), width \(B\), depth \(d\), feed per minute \(f_m\), and number of passes \(i\):

\[
t = \frac{L + \text{approach} + \text{overtravel}}{f_m} \times i
\]

For face milling, approach depends on cutter diameter and depth of cut: \(\sqrt{d(D-d)}\).

**Exam tip:** feed per tooth \(f_z\), number of teeth \(z\) and spindle speed \(N\) give table feed \(f_m = f_z z N\); always convert units before calculating time.

## Indexing
**Definition:** indexing rotates the workpiece through a precise angle between cuts, using a dividing head with a worm and worm wheel (ratio usually 40:1).

- **Simple indexing:** the crank turns \(40/N\) revolutions for \(N\) divisions; use a hole plate to represent the fraction.
- **Differential indexing:** for divisions not available with simple indexing, the dividing head spindle is geared to the table lead screw so the plate rotates while the crank turns - expands the range of divisions.
- **Compound indexing** uses two hole circles and a second rotation of the plate.

The indexing calculation is central to gear cutting, splines and hexagon milling.

## Quick self-check
1. *Differentiate up and down milling.* Up: feed opposes cutter rotation, chip grows from zero. Down: feed with rotation, chip starts at maximum, needs backlash elimination.
2. *Write the table feed formula.* \(f_m = f_z z N\) (feed per tooth x teeth x spindle speed).
3. *How many crank turns for 15 divisions with a 40:1 head?* \(40/15 = 2\frac{2}{3}\) turns, using a hole plate for the fraction.
