# Industrial Process Control (IC401) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

Module 4 treats the machinery at the heart of most plants: pumps and compressors. It covers system curves, operating points, on-off and throttling control, and compressor surge protection. The aim is to match machine curve, system curve and control method safely.

## Pump System Curves

A system curve plots the head needed to move a given flow through the system against that flow.

- It has two parts: constant static head (elevation and pressure difference) plus a friction pressure component.
- Friction head rises roughly with the square of flow in turbulent flow: h_f ∝ Q².
- The operating point of a pump is where the pump head-capacity curve crosses the system curve.
- Throttling a valve steepens the system curve; changing speed moves the pump curve.

## Control of Centrifugal Pumps

The head-capacity curve shows head falling as flow rises, with efficiency contours around the best-efficiency point.

- On-off level control: a level switch starts and stops the pump; simple but gives cycling and wear.
- On-off flow control and on-off pressure control: the pump or a valve switches at a limit; useful for batch or low-duty service.
- Throttling flow control: a valve on the discharge changes the operating point; effective but wastes energy.
- Speed control (VFD) is more efficient because it moves the pump curve instead of adding resistance.

**Exam tip:** The operating point is always the intersection of pump curve and system curve - draw both before choosing a control method.

## Control of Rotary Pumps

Rotary (positive-displacement) pumps deliver nearly constant flow regardless of pressure.

- On-off control: start/stop the drive for level or pressure limits.
- Throttling and safety control: never throttle the discharge to zero; a relief valve or bypass is mandatory to protect the pump and line.
- A bypass with a control valve is preferred when continuous flow is needed.

## Control of Centrifugal Compressors

Capacity control methods include suction throttling, discharge throttling, speed control, inlet guide vanes and recycle (spill-back).

- Curves of a centrifugal compressor: head versus flow at several speeds, a surge line on the left, and efficiency islands.
- Surge occurs when flow falls below the surge limit: flow reverses momentarily and the machine vibrates violently; it can destroy the compressor.
- Suction throttling, constant-pressure system: suction pressure is held constant by a valve; capacity follows the system.
- Suction throttling, mostly friction system: the system curve is dominated by friction, so throttling moves the operating point sharply.
- Discharge throttling, mostly friction system: a valve downstream controls flow but wastes energy and adds heat.
- Surge control (fixed set point): a flow controller opens a recycle valve when measured flow drops below a fixed value.
- Antisurge control: a dynamic scheme using flow and pressure ratio across the compressor to keep the operating point a safe margin right of the surge line; it opens the recycle valve fast.

**Exam tip:** Surge is a flow-reversal instability, not just low flow: antisurge action must be fast and reliable, with a recycle path that does not overheat the gas.

## Quick self-check

1. Where is the operating point of a pump?
   - At the intersection of the pump head-capacity curve and the system curve.
2. Why must a rotary pump have a relief valve?
   - It is positive displacement and can generate excessive pressure if its discharge is blocked.
3. What is compressor surge?
   - A violent flow reversal that occurs when compressor flow falls below the surge limit.
