# Secure Mobile Application Development (CCT292) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the mobile computing landscape - systems, interfaces, embedded basics, cloud and big-data context, and security/privacy concerns - before moving to Android: framework setup and the core concepts of app components, resources and the manifest. It closes with a case study of the 2014 Snapchat data breach.

## Mobile systems overview
- A mobile system is a compact computing platform with constrained CPU, memory, battery and screen, connected through wireless networks.
- Layers: hardware (SoC, sensors, radios), operating system (Android, iOS), middleware/runtime, and applications.
- Constraints drive design: energy efficiency, intermittent connectivity, small form factor and diverse devices.
- Mobile OS markets are dominated by Android and iOS; Android is a Linux-based, open-source stack with a Java/Kotlin application layer.

## Mobile interface and application optimizations
- UI design for touch: large targets, minimal typing, responsive feedback, adaptive layouts for varying screen sizes and densities.
- Performance choices: avoid blocking the main thread, cache data, use lazy loading, batch network calls, and respect battery/network conditions (Doze, background limits).
- Optimize for perceived speed: instant feedback, skeleton screens, offline-first storage with synchronization.

## Mobile embedded system basics
- An embedded system is a dedicated computer inside a device; mobile embedded systems combine a microprocessor/SoC with sensors (GPS, accelerometer, camera) and actuators.
- Real-time behaviour matters for audio, video and radio; the OS schedules tasks with priorities and interrupts.
- Memory is limited and power is critical: techniques include dynamic voltage/frequency scaling and sleep states.

## Mobile cloud computing concepts
- Mobile Cloud Computing (MCC) offloads storage and computation from the device to cloud data centres, extending battery life and capability.
- Big data applications in mobile systems: user telemetry, recommendations, location analytics and personalization, all fed by large streams from devices.
- Data security and privacy protection: minimize collected data, encrypt in transit and at rest, use permission models, and comply with privacy regulation.

## Android apps: framework and key concepts
- Setup: install Android Studio, JDK, SDK platforms and build tools; an emulator or physical device; Gradle builds the project.
- **App components:** Activity (UI screen), Service (background work), Broadcast receiver (system/app events), Content provider (structured data sharing).
- **Resources** (res/): layouts, strings, images, styles, with qualifiers for locale, screen size and dark mode; accessed through R references.
- **Manifest** (AndroidManifest.xml): declares package, components, permissions, hardware features and launcher entry point; it is the security contract of the app.
- Security basics: least-privilege permissions, exported components, intent filters, and signature-based trust between apps.

## Case study: Snapchat data breach (2014)
- Attackers abused the "Find Friends" feature to enumerate phone numbers, linking them to usernames and exposing ~4.6 million names and numbers.
- Root causes: weak abuse prevention and rate limiting, insufficient verification, and privacy protection that relied on obscurity.
- Lessons: threat-model public endpoints, rate-limit enumeration, do not expose personal data without consent, and treat privacy as a design requirement.

## Quick self-check
1. Name the four Android app components. Activity, Service, Broadcast receiver, Content provider.
2. What does the manifest declare? The app's package, components, permissions and hardware requirements.
3. What is MCC in one line? Offloading mobile storage/computation to cloud infrastructure over wireless networks.
