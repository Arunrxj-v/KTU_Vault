# Introduction to Industrial Automation (RAT282) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the elements of CNC systems, including servo and stepper drives and automatic tool and pallet changers. It then examines material handling and identification technologies and the sensor systems used for automated inspection and machine vision.

## Servomotors and Servo System Design Trends
- A servomotor is a closed-loop actuator whose output (position, speed or torque) follows a command; feedback comes from an encoder or resolver.
- A servo system = controller + drive amplifier + motor + feedback sensor; the controller compares command with feedback and corrects the error.
- Design trends: digital drives, high-resolution encoders, brushless AC motors, field-oriented control and CNC-integrated motion control.
**Exam tip:** Draw the closed-loop block diagram; questions frequently ask the function of each block.

## Stepper Motors and Controls
- A stepper motor moves in discrete angular steps when its windings are energized in sequence; it is an open-loop digital actuator.
- Step angle = 360° / (steps per revolution); resolution can be improved by microstepping.
- Types: variable reluctance, permanent magnet and hybrid; controls supply pulse and direction signals.
**Example:** A motor with 200 steps/rev has a step angle of 1.8°.
**Exam tip:** Mention open-loop operation and pulse-train control as the key contrast with servos.

## Automated Tool Changers and Pallet Changers
- A tool changer (ATC) swaps cutting tools between a magazine and the spindle under program control, reducing idle time; common types are drum, chain and carousel.
- Pallet changers exchange workpieces on pallets so machining continues while parts are loaded and unloaded.
- Benefits: higher machine utilization, unattended operation and support for FMS cells.

## Material Handling: Overview and Design Considerations
- Material handling moves, stores, protects and controls materials through the plant.
- Principles: minimize handling, use gravity, standardize loads, keep flow continuous and paths direct.
- Design considerations: part size and weight, volume, distance, layout, safety, and compatibility with manufacturing and storage.
**Exam tip:** Learn a few clear principles rather than trying to reproduce a long list exactly.

## Material Transport, Storage and AS/RS
- Transport systems: conveyors, cranes, industrial trucks, AGVs and monorails.
- Storage systems range from bulk and rack storage to automated storage and retrieval systems (AS/RS) with aisles, racks, stacker cranes and a control computer.
- AS/RS benefits: high storage density, accurate inventory control, fast retrieval, and less labour and damage.
**Exam tip:** Sketch an AS/RS and label rack, stacker crane, aisle, pick station and control system.

## Automatic Guided Vehicles (AGVs)
- AGVs are driverless computer-controlled vehicles for horizontal transport; guidance may be wire, tape, laser or natural-feature SLAM.
- Traffic control manages routing, blocking and collision avoidance; onboard control handles pickup, drop and safety sensors.
**Exam tip:** State the guidance methods and safety sensors; both are common short-answer items.

## Automatic Part Identification
- Identification methods attach or read data about parts: barcodes, RFID tags, optical character recognition and magnetic stripe.
- Barcodes are cheap and need line-of-sight; RFID reads without sight and can be rewritten, but costs more.
- Identification lets the controller route parts, track work-in-progress and select programs automatically.

## Sensor Systems for Automated Inspection and Machine Vision
- Automated inspection sensors measure presence, dimension, thickness, surface and colour; contact gauging uses LVDTs or encoders, while non-contact uses laser, capacitive or vision.
- Automatic gauging and size control feed measurements back to adjust machining (closed-loop size control).
- Machine vision: camera + illumination + frame grabber + processing software performs recognition, measurement, defect detection and robot guidance.
**Exam tip:** Describe the machine vision chain: lighting, camera, digitization, processing, decision.

## Quick self-check
1. What is the main difference between a stepper motor and a servomotor? A stepper runs open-loop on pulse counts; a servo runs closed-loop with feedback.
2. What is the function of an AS/RS? Automated, dense storage and retrieval of loads under computer control.
3. Name three components of a machine vision system. Camera, illumination and image-processing software (plus a frame grabber/computer).
