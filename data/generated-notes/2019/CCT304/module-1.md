# Cyber Forensics (CCT304) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the foundations of computer forensics and investigation: how an investigation is prepared and conducted, how digital evidence is acquired and handled, the standards that govern the process, and how incident response connects to forensic practice.

## Introduction to computer forensic investigations
Computer forensics is the application of scientific investigation techniques to digital devices to preserve, acquire and analyse evidence acceptable in court. A forensic investigation is typically triggered by an incident, a complaint, or corporate policy; the investigator documents what happened, who did it, how, and what damage resulted, while preserving evidential integrity.

## The forensic investigation process
The process usually follows: preparation, identification, preservation, acquisition/collection, examination, analysis, reporting, and presentation in court. Each step should be documented in a chain of custody. Investigators must also consider legal authority (warrant or consent), scope, and privacy before touching a system.

## Preparing for computer investigations
Preparation covers training, tools, lab setup, procedures and legal groundwork. A written plan defines the incident, the scope, the team, communication, and the handling of evidence. Private (corporate) investigations differ from public (law-enforcement) ones in legal powers, reporting obligations and the rules of evidence they must satisfy.

## Public and private investigations
Public investigations are conducted by police or agencies under statutory powers, with warrants, legal warnings and court testimony. Private investigations are conducted by employers or consultants under company policy and contracts, with less compulsion but possible civil-litigation implications; evidence may still be handed to police.

## Data acquisition and storage formats for digital evidence
Acquisition copies data from the suspect medium in a forensically sound manner. Common storage formats include the raw/dd image, EnCase E01 (with compression and metadata), AFF, and VHD; images are usually verified with MD5/SHA hashes. Live acquisition captures volatile data (memory, network state) that would be lost on shutdown.

## Determining the best acquisition method
The choice depends on whether the system is on or off, whether the device is encrypted, the time available, and the legal scope. Static (dead-box) acquisition is preferred when possible; live acquisition is necessary for running systems, memory, and encrypted volumes. Always document the method and hash every image.

## Forensic protocol for evidence acquisition
The protocol: photograph the scene, note the state, do not alter data, use write blockers, work on copies, record hashes before and after, label and seal devices, and keep a chain of custody. A trusted toolkit and a clean forensics workstation are used for analysis.

## Digital forensics standards and guidelines
Standards such as ISO/IEC 27037 (identification, collection, acquisition, preservation), ISO/IEC 17025 for lab competence, NIST guidelines, and the ACPO principles define good practice. They emphasise minimal handling, auditability, repeatability and competence.

## Incident response stages
Typical stages: preparation, identification/detection, containment, eradication, recovery, and lessons learned. Forensics supports the identification and analysis phases; response must balance stopping an attack with preserving evidence.

## Digital evidence: identification, collection, processing, seizing, documenting and storing
Evidence must be identified (what is relevant), collected without alteration, processed (imaged, hashed, indexed), seized lawfully, documented in notes and forms, and stored securely with access control and climate protection. Each step preserves admissibility.

## Contingency planning for image acquisitions
Plan for failures: spare disks of adequate capacity, verified images, duplicate copies in separate locations, tested restore procedures, and documented hashes so an image can be validated later. Encryption and secure storage protect the evidence copy.

## Quick self-check
1. What is a chain of custody? The documented record of who handled evidence, when, and how, preserving its integrity.
2. Why are write blockers used? To prevent the investigator's system from modifying the suspect medium.
3. What is the difference between public and private investigations? Public ones are conducted by law enforcement under statutory powers; private ones by organisations under policy and contract.
