# Manufacturing Process (PBMRT404) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Non-conventional processes remove material without a sharp tool, using thermal, electrochemical, chemical or mechanical energy. They suit hard, brittle, heat-sensitive or complex geometries. The module also introduces additive manufacturing, rapid prototyping, stereolithography and the LIGA process.

## Non-conventional machining
- **EDM (Electrical Discharge Machining)** - controlled sparks between a shaped electrode and a conductive work piece submerged in a dielectric (kerosene, deionised water). Material is removed by local melting and vaporisation. There is no cutting force, so fragile parts and hardened tool steel can be machined; the electrode wears. **Wire EDM** uses a travelling wire for 2-D profiles and dies.
- **ECM (Electrochemical Machining)** - the work is the anode in an electrolyte (NaCl or NaNO3 solution); material dissolves ionically, following Faraday's laws. There is almost no tool wear, the finish is good, and there is no thermal damage, but the sludge and electrolyte need handling. Used for deburring and turbine blade shaping.
- **USM (Ultrasonic Machining)** - a magnetostrictive or piezoelectric transducer vibrates a shaped tool at ~20 kHz in an abrasive slurry; the abrasives hammer the work. Best for hard, brittle materials such as glass and ceramics, with a small heat-affected zone.
- **EBM (Electron Beam Machining)** - a focused electron beam in a vacuum melts and vaporises material; very high power density and narrow kerf, used for fine drilling and welding.
- **LBM (Laser Beam Machining)** - a focused, coherent light beam melts/vaporises material; used for cutting, drilling and marking many materials, with a small heat-affected zone.
- **WJM (Water Jet Machining)** - a high-pressure water jet cuts soft, fibrous or heat-sensitive materials (plastics, food, paper) without thermal damage.
- **AWJM (Abrasive Water Jet)** - abrasives are added to the jet to cut metals, glass and composites with a small heat-affected zone and low force.
- **PCM (Photochemical Machining)** - photoresist is exposed through a mask, developed, and the exposed metal is etched chemically; burr-free thin parts such as fine screens and lead frames.

**Process capabilities:** EDM gives high accuracy on conductive hard materials; ECM gives excellent surface finish with no tool wear; USM is limited to brittle materials; LBM and EBM give fine features with heat effects; WJM/AWJM give no heat effect but lower dimensional accuracy.

## Additive manufacturing and rapid prototyping
Additive manufacturing (AM) builds parts layer by layer directly from a 3-D CAD model, rather than removing or forming material.
- **Rapid prototyping** is the early name for the same idea, used to make models quickly for evaluation.
- Common steps: CAD model -> STL file -> slicing -> layer fabrication -> post-processing.
- Technologies include fused deposition modelling (extruded filament), selective laser sintering and stereolithography.

**Stereolithography (SLA)** cures a liquid photopolymer resin with a UV laser, tracing each layer on a platform that drops into the vat; it gives fine resolution but needs support structures and post-curing. Related processes are LOM (laminated object manufacturing) and SLS.

## LIGA process
LIGA comes from the German **LI**thographie, **G**alvanoformung, **A**bformung (lithography, electroforming, moulding):
1. **Lithography** - deep X-ray exposure of a thick photoresist through a mask.
2. **Electroforming** - filling the developed resist structure with metal by electrodeposition.
3. **Moulding** - using the metal structure as a mould for mass replication in plastic or ceramic.

LIGA produces very tall, high-aspect-ratio microstructures (hundreds of micrometres tall with sub-micrometre accuracy) for MEMS, nozzles and micro-optics. Its main drawback is the cost of the X-ray synchrotron source.

**Exam tip:** Match each process to its energy source - EDM thermal, ECM electrochemical, USM mechanical, PCM chemical.

## Quick self-check
1. Which process requires the work to be conductive? - EDM (and ECM, which needs a conducting anode).
2. What is the role of the abrasive in USM? - It impacts the work surface and causes brittle fracture.
3. Name the three stages of LIGA. - Lithography, electroforming, moulding.
