# FLUID MECHANICS AND MACHINERY (ME200) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module establishes the properties of fluids and the laws of fluid statics. It covers pressure measurement with piezometers and manometers, the hydrostatic force on plane and inclined surfaces, and the buoyancy and stability of immersed and floating bodies.

## Properties of Fluids
- Density \(\rho=m/V\); specific weight \(\gamma=\rho g\); specific gravity \(S=\rho/\rho_{water}\); specific volume \(v=1/\rho\).
- Dynamic viscosity \(\mu\) (Pa·s) resists shear; kinematic viscosity \(\nu=\mu/\rho\) (m²/s).
- Types of fluids: Newtonian (constant \(\mu\)), non-Newtonian (dilatant, pseudoplastic, Bingham), ideal (inviscid) and real.
- Newton's law of viscosity: \(\tau=\mu\frac{du}{dy}\) - shear stress is proportional to the velocity gradient.

## Pressure Measurement
Pressure is force per area, \(p=F/A\); pressure head is \(h=p/(\rho g)\). Gauge pressure is measured relative to atmosphere, absolute pressure relative to vacuum, and vacuum pressure is below atmosphere.
- Piezometer: a vertical tube in the liquid; \(p=\rho gh\). Only for liquids and positive gauge pressure.
- Simple manometer (U-tube): \(p=\rho_m g h_m\) for a gas, or \(\rho g h_1=\rho_m g h_2\) in general.
- Differential manometer: \(p_1-p_2=(\rho_m-\rho)gh\) for the same liquid in both limbs.
**Exam tip:** Work from one end of a manometer to the other: add pressure for each liquid column going down, subtract going up.

## Fluid Statics - Pressure Distribution
For a static fluid \(\frac{dp}{dz}=-\rho g\), so \(p=p_0+\rho gh\). Pressure is the same at the same depth in a continuous fluid, acts normal to surfaces, and is independent of the shape of the container.

## Hydrostatic Force and Centre of Pressure
On a plane surface: \(F=\rho g A\bar h\), where \(\bar h\) is the depth to the centroid. For an inclined plane at angle \(\theta\): \(F=\rho g A\bar y\sin\theta\), where \(\bar y\) is the distance to the centroid along the plane.
The centre of pressure is at \(y_{cp}=\bar y+\frac{I_G}{A\bar y}\), with \(I_G\) the second moment about the centroidal axis (\(bd^3/12\) for a rectangle).
- The centre of pressure is always below the centroid.
- For a vertical rectangle with one edge at the surface: \(F=\frac{1}{2}\rho g bH^2\) and \(y_{cp}=\frac{2}{3}H\).

## Buoyancy and Metacentre
Archimedes' principle: the buoyant force equals the weight of displaced fluid, \(F_B=\rho g V_{submerged}\).
- The centre of buoyancy B is the centroid of the displaced volume.
- The metacentre M is the intersection of the buoyancy-force line after a small tilt with the original vertical line.
- Metacentric height \(GM=BM-BG\), with \(BM=I/V\) for small angles. If \(GM>0\) the floating body is stable, if \(GM<0\) it is unstable, and if \(GM=0\) it is neutral.
- For fully submerged bodies stability depends on whether B is above G.

## Quick self-check
1. What is the relation between kinematic and dynamic viscosity?
   *\(\nu=\mu/\rho\).*
2. Where does the centre of pressure lie relative to the centroid?
   *Always below the centroid for a submerged plane surface.*
3. What condition makes a floating body stable?
   *A positive metacentric height, i.e. the metacentre above the centre of gravity.*
