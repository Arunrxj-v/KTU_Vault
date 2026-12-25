# Introduction To Mobile Computing (CST415) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Mobile computing studies systems that keep computing available while the user moves. This module defines the field, describes the hardware and software building blocks, lists typical applications, and introduces the constraints that shape every later design decision.

## What is mobile computing?
Mobile computing is a paradigm in which a user carries a computing device and accesses services while physically moving, using wireless communication instead of a fixed wired connection.

Key points:
- It combines three elements: mobile hardware, wireless connectivity, and mobility-aware software.
- The device may be a smartphone, tablet, laptop, wearable, or embedded controller.
- Computation can run locally, on a remote server, or split between the two.
- "Anywhere, anytime" access is the goal; limited resources are the reality.

**Exam tip:** Define mobile computing by naming all three components - device, network, application - rather than only saying "computing while moving".

## Characteristics of mobile computing
- **Mobility:** the device and user change location, so the network must track and reroute traffic.
- **Portability:** devices are small and battery-powered, which limits CPU, memory, and screen size.
- **Connectivity:** wireless links vary in quality and are often intermittent.
- **Location awareness:** many applications depend on knowing where the device is.

## Mobile devices and platforms
A mobile device contains a processor, memory, radio interfaces, sensors, a battery, and an operating system. Common platforms include Android and iOS on phones and tablets, plus wearables and embedded systems such as in-vehicle units.

A useful distinction: a *mobile device* is hardware that moves; *mobile computing* is the whole system of device, network, and application working together.

## Applications
- Mobile commerce, banking, and payments
- Healthcare monitoring and telemedicine
- Location-based services and navigation
- Messaging, social media, and entertainment
- Field work: inventory, delivery tracking, emergency response
- Education and mobile learning

## Challenges and limitations
- Limited bandwidth, latency, and variable link quality
- Battery and energy constraints
- Small screens and constrained input
- Heterogeneity of devices, operating systems, and networks
- Security and privacy risks on untrusted wireless networks
- Disconnection and intermittent connectivity

A useful design principle is *constraint-aware design*: place work where resources are cheap - cache on the device, compute in the cloud, and compress when bandwidth is scarce.

## Quick self-check
1. What are the three main components of mobile computing? - Mobile hardware, wireless network, and mobility-aware software.
2. Name two resource constraints of mobile devices. - Limited battery energy and limited processing/memory.
3. Why is location awareness important? - Services such as navigation, delivery, and emergency response depend on the user's position.
