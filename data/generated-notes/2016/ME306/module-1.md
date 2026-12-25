# Advanced Manufacturing Technology (ME306) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces the need for non-traditional and micro/nano machining, the complete powder metallurgy route from powder production to sintering, the working of programmable logic controllers, and the positioning systems used on numerically controlled machine tools.

## Traditional, non-traditional and micro/nano machining
Traditional machining removes material with a cutting tool that is harder than the work, using shear deformation, friction and heat. It is fast and economical for ductile metals but struggles with very hard, brittle or heat-sensitive materials.
Non-traditional processes use electrical, thermal, chemical or kinetic energy instead of a sharp edge, so they can machine hardened steel, ceramics, glass and superalloys without significant cutting force. Material removal rate is usually lower than conventional machining.
Micro and nano machining remove material at micrometre to nanometre ranges, where tool-edge radius and unit removal dominate. They are used for MEMS, optics and precision moulds.
**Exam tip:** Compare processes by energy source, removal mechanism and surface finish.

## Powder production methods
- **Atomization:** molten metal is broken into droplets by a high-pressure gas or water jet. Gas gives spherical, low-oxide powders; water gives irregular particles with higher oxidation.
- **Electrolysis:** metal is deposited from an aqueous salt solution as a spongy deposit that is crushed into powder - very pure and dendritic.
- **Reduction of oxides:** metal oxides (for example mill scale) are reduced with carbon monoxide or hydrogen at high temperature, giving sponge-like powder.
- **Carbonyl process:** metal carbonyl compounds (iron, nickel) are decomposed thermally into extremely fine, pure powder.

## Powder characteristics
Fine powders have a high surface-to-volume ratio and tend to agglomerate. Important characteristics are particle size and size distribution, shape (spherical, irregular, flake), apparent density, flow rate, compressibility, green strength and purity. They control compaction behaviour and the final sintered density.

## Mixing, compaction and sintering
Mixing blends powders with lubricants and alloying additions to obtain uniformity. Compaction consolidates the powder into a compact: die pressing, cold isostatic pressing (CIP - wet bag or dry bag) and hot isostatic pressing (HIP). Die-wall friction causes a pressure gradient, so density is not uniform in the compact.
Sintering is the thermal bonding of particles below the melting point. The driving force is the reduction of surface energy, which shrinks the pores. Mechanisms include solid-state diffusion (surface, grain-boundary and volume), evaporation-condensation, plastic flow and viscous flow in liquid-phase sintering. Stages are initial necking, intermediate pore channelization and final pore closure.
Impregnation fills open pores with oil or resin; infiltration fills them with a lower-melting-point metal. Powder metallurgy gives near-net shapes with little waste, but parts are porous, dies are expensive and shapes are limited.

## Programmable logic controllers
A PLC is a rugged industrial computer that replaces relay panels. It contains a CPU, memory, input/output modules, a power supply and a programming device. It runs a cyclic scan: read inputs, execute the ladder program, update outputs.
Ladder logic represents relays as contacts and coils. Timers (on-delay, off-delay) and counters solve simple sequencing problems such as motor start-stop with delay.
**Exam tip:** Advantages are reprogrammability, compact size, reliability, diagnostics and easy modification - worth memorising.

## Positioning systems
- **Point-to-point:** the tool moves to a coordinate; path between points is uncontrolled (drilling).
- **Straight cut:** motion parallel to one axis while cutting.
- **Contouring:** continuous path control of several axes at once for curved profiles.

Incremental systems position relative to the previous location; absolute systems use a fixed datum. Open-loop drives use stepper motors without feedback; closed-loop drives use servo motors with encoders. Contouring control loops combine a position loop, a velocity loop and interpolation to keep the tool on the programmed path.

## Quick self-check
1. Why are non-traditional processes used on hardened materials?
   - They remove material by electrical, thermal, chemical or kinetic energy rather than a cutting edge.
2. What is the driving force for sintering?
   - Reduction of surface energy of the powder mass.
3. What is the difference between open-loop and closed-loop positioning?
   - Open loop has no feedback; closed loop uses encoders and servo control.
