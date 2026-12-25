# DC MACHINES & TRANSFORMERS (EE205) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module applies the DC machine equations to motors: back EMF and torque, classification and characteristics, starting with a three-point starter, braking methods, speed control, power flow and efficiency, and the standard tests - Swinburne's, Hopkinson's, retardation and separation of rotational losses.

## Back EMF and torque equation
In a motor the armature rotates in the field and generates a back EMF Eb that opposes the supply voltage.
- Eb = V - IaRa, hence Ia = (V - Eb)/Ra.
- Torque: T = Pdev/ω = EbIa/(2πN/60), and in general T = (P/2πA)φZIa ≈ 0.159φZIa(P/A) N·m.
- Shunt motor: flux nearly constant, so T ∝ Ia and N ∝ Eb/φ. Series motor: flux ∝ Ia (unsaturated), so T ∝ Ia² and N ∝ 1/Ia.
**Exam tip:** Back EMF is the key concept - armature current adjusts automatically to meet the load torque.

## Classification, steady-state equations and characteristics
- Shunt, series, separately excited and compound motors all obey V = Eb + IaRa.
- Shunt motor: nearly constant speed and good speed regulation; series motor: high starting torque with speed falling as load rises; compound motors combine both.
- The three standard characteristics are torque-current, speed-current and speed-torque.
**Exam tip:** A series motor must never be started unloaded - its speed can rise dangerously.

## Starting and the three-point starter
At start Eb = 0, so Ia = V/Ra is very large and a starting resistance is needed to limit it.
- A three-point starter has terminals L, A and F, a no-volt release, an overload release and a handle moving over resistance studs.
- The no-volt release holds the handle while field current flows and releases it on supply failure.
- The overload release trips on excessive current.
**Exam tip:** As the motor speeds up the handle cuts out resistance; the field circuit must never be broken by the starter.

## Braking
- **Regenerative braking:** the motor generates when Eb > V and returns energy to the supply (hoists, traction).
- **Dynamic braking:** the armature is disconnected and closed through a resistor, dissipating energy as heat.
- **Plugging:** armature supply connections are reversed so torque opposes rotation; current must be limited by resistance.
**Exam tip:** These are "concepts only" in the syllabus - learn the principle and a typical application of each.

## Speed control
- **Field control:** reduce field flux to raise speed above base speed (constant-power region).
- **Armature control:** vary armature voltage or add armature resistance to lower speed below base speed (constant-torque region).
- Series motors use tapped fields, diverters and armature-resistance control; shunt motors use field and armature control.
**Exam tip:** N ∝ Eb/φ explains every method - change Eb, change φ, or both.

## Power flow, losses, efficiency and testing
- Power flow: electrical input VIL → field and copper losses → developed power EbIa → iron, friction and windage → mechanical output.
- Efficiency η = output/input; maximum efficiency occurs when constant losses equal variable copper losses.
- **Swinburne's test:** no-load test giving constant losses and predicted efficiency without loading.
- **Hopkinson's test:** two identical machines coupled, one driving the other as a motor-generator set; accurate at full load.
- **Retardation test:** measures inertia and rotational losses from the deceleration curve.
- **Separation of rotational losses:** no-load tests at varying excitation separate iron loss from friction and windage.
**Exam tip:** Swinburne's test cannot reveal commutation quality or stray-load loss - state this limitation.

## Quick self-check
1. Why is a starter needed for a DC motor? - At start Eb = 0, so Ia = V/Ra would be excessively large.
2. What does Eb = V - IaRa imply? - Armature current settles at the value that balances the load torque.
3. What does Swinburne's test determine? - Constant losses and predicted efficiency without loading the machine.
