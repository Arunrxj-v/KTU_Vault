# Introduction To Mobile Computing (CST415) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module looks at what runs on mobile devices: operating systems, application models, user experience, security, location services, and energy management.

## Mobile operating systems
A mobile OS manages hardware, exposes APIs, and isolates applications.

- Android uses a Linux kernel with an application framework and Java/Kotlin APIs; iOS is a closed ecosystem with Swift/Objective-C APIs.
- Core concepts include processes, permissions, application lifecycle, and storage.
- Sandboxing isolates apps, while permissions gate access to camera, location, and sensors.

## Application development
Most mobile apps follow a client-server model: a thin client for the interface plus a backend.

- **Responsive design:** adapt to screen size, orientation, and input method.
- **Offline-first:** store locally and synchronise when connected.
- **Push notifications** inform users without polling.

**Exam tip:** Mention offline-first operation and battery awareness as mobile-specific design concerns.

## Mobile security and privacy
Threats include malware, phishing, insecure networks, physical loss, permission abuse, and data leakage.

Defences:
- Encrypt storage and transport (TLS).
- Authenticate users (passwords, biometrics, tokens).
- Minimise permissions and rely on sandboxing.
- Enable updates, remote wipe, and secure coding practices.

## Location-based services and mobile commerce
GPS, Wi-Fi positioning, and cell triangulation provide location. Location-based services include navigation, ride-hailing, geofencing, and targeted advertising. Privacy requires consent and data minimisation. Mobile payments (NFC, UPI, wallets) depend on strong authentication.

## Energy management
Battery life is a primary constraint. Techniques include offloading computation to cloud or edge, duty-cycling radios, batching network requests, efficient rendering, and measuring energy per feature.

## Mobile testing and deployment
- Test on real devices and emulators across screen sizes, OS versions, and network conditions.
- Automated UI and unit tests catch regressions; crash reporting and analytics catch field issues.
- Distribution through app stores involves signing, review, staged rollouts, and updates.
- Accessibility (scalable text, screen-reader labels, contrast) widens usability.

Deployment is continuous: apps update frequently, so backward compatibility and migration of local data matter.

## Quick self-check
1. What is an app sandbox? - An isolated environment that limits an app's access to other apps and system resources.
2. Name two mobile security defences. - TLS encryption and permission minimisation.
3. What is computation offloading? - Moving processing to a cloud or edge server to save device energy.
