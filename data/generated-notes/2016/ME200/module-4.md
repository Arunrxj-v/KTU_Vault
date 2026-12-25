# FLUID MECHANICS AND MACHINERY (ME200) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies momentum theory to jets striking plates and vanes, introduces velocity triangles, classifies turbines and pumps, and describes the working of Pelton, Francis and Kaplan turbines, centrifugal pumps and reciprocating pumps with their heads and efficiencies.

## Impact of Jets
A jet of area A and velocity V delivers a force by momentum change.
- Fixed vertical flat plate: \(F=\rho AV^2\).
- Moving vertical flat plate at speed u: \(F=\rho A(V-u)^2\); work \(=Fu\); efficiency is maximum at \(u=V/3\), giving \(\eta_{max}=2/3\).
- Fixed curved vane deflecting the jet through angle θ: \(F=\rho AV^2(1+\cos\theta)\); moving vane: \(F=\rho A(V-u)^2(1+\cos\theta)\).
**Exam tip:** Use the relative velocity \(V-u\) at the vane and the absolute velocity for the work done.

## Velocity Triangles
The triangle relates absolute velocity V, blade velocity u and relative velocity \(V_r\): \(\vec V=\vec u+\vec V_r\). The components are whirl velocity \(V_w\) and flow velocity \(V_f\). Work done per unit mass is \(u(V_{w1}-V_{w2})\), which is the basis of Euler's turbine equation.

## Classification of Turbines and Pumps
- Turbines: impulse (Pelton - pressure constant, kinetic energy) and reaction (Francis - mixed flow, medium head; Kaplan - axial flow, low head, adjustable blades). They are classified by head, direction of flow and specific speed.
- Pumps: centrifugal (rotodynamic) and reciprocating (positive displacement).

## Pelton Turbine
High head, low discharge; a wheel with buckets split by a ridge, with the jet deflected about 165°. For head H, the work done per second is \(\rho Q u(V_{w1}-V_{w2})\). Hydraulic efficiency is maximum near \(u\approx0.5V\). Overall efficiency \(=\eta_h\eta_v\eta_m\).

## Francis and Kaplan Turbines
Francis: water enters radially through guide vanes and leaves axially - medium head, high discharge. Kaplan: propeller type with adjustable blades - low head, very high discharge, good part-load efficiency. Both are reaction turbines, so the pressure drops across the runner.

## Centrifugal Pump
The impeller rotates, centrifugal action throws water outward and increases its pressure and kinetic energy; the volute or diffuser converts velocity head into pressure head.
- Head developed: Euler head \(H=\frac{u_2V_{w2}-u_1V_{w1}}{g}\) (problems not required).
- Efficiencies: manometric, volumetric, mechanical and overall.
- Priming: filling the casing with water before starting, to remove air and allow suction.
- Cavitation: vapour bubbles form where pressure falls below vapour pressure and collapse on the impeller; avoid it by keeping NPSH available above NPSH required.

## Reciprocating Pump
A piston in a cylinder draws water through a suction valve and delivers it through a delivery valve on alternate strokes.
- Theoretical discharge \(Q_{th}=ALN/60\) (single acting).
- Slip \(=(Q_{th}-Q_{act})/Q_{th}\times100\%\); negative slip occurs when actual discharge exceeds theoretical (usually with a long suction pipe and low head).
- Work \(=\rho gQH\); power \(=\rho gQH/\eta\). Air vessels reduce the acceleration head and smooth the flow.

## Quick self-check
1. Where is the efficiency of a jet on a moving plate maximum?
   *At u = V/3, giving 2/3.*
2. Which turbine suits low head and high discharge?
   *The Kaplan turbine.*
3. Why is priming needed in a centrifugal pump?
   *To remove air so the impeller can create suction and move water.*
