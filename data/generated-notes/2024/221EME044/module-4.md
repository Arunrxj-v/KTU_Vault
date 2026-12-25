# Nano And Micro Manufacturing (221EME044) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers measurement and characterisation at micro/nano scale, packaging and reliability, and the main application areas, including MEMS, nanoelectronics, nanomedicine and nanomaterials, with a closing look at safety and standards.

## Metrology and characterisation

Characterisation verifies dimension, structure, composition and properties.

Key tools:
- **Optical microscopy** – limited by diffraction to roughly half the wavelength (~200 nm).
- **Scanning electron microscopy (SEM)** – electron beam; resolution a few nm; needs conductive coating for insulators.
- **Transmission electron microscopy (TEM)** – atomic-scale imaging of thin specimens; lattice resolution.
- **Atomic force microscopy (AFM)** – tip scans surface; sub-nanometre vertical resolution, 3-D topography.
- **Scanning tunnelling microscopy (STM)** – atomic resolution on conductive samples via tunnelling current.
- **Profilometry, ellipsometry, XRD, Raman, XPS/SIMS** – thickness, crystal structure, composition.

Key points:
- Each technique trades off resolution, sample damage, speed and information type.
- Calibration standards are essential for reproducibility.
- In-line metrology enables statistical process control in fabrication.

**Exam tip:** Match the technique to the question: topography → AFM; composition → XPS/SIMS; crystal structure → XRD; atomic imaging → STM/TEM.

## Packaging and reliability

Packaging protects the device, provides electrical interconnection and dissipates heat.

Key points:
- Wire bonding, flip-chip, through-silicon vias (TSV), wafer-level packaging.
- MEMS packaging is harder: moving parts need protection while remaining exposed to the environment (pressure sensors, accelerometers).
- Failure mechanisms: stiction, fatigue, corrosion, electromigration, thermal stress, contamination.
- Reliability testing: thermal cycling, vibration, humidity, accelerated life tests.

## Applications of micro/nano manufacturing

- **Electronics:** transistors, memory, displays, power devices.
- **MEMS:** accelerometers, gyroscopes, pressure sensors, microphones, inkjet heads.
- **Photonics:** LEDs, lasers, waveguides, metamaterials.
- **Biomedical:** lab-on-chip, biosensors, drug delivery, implants, tissue engineering.
- **Energy:** solar cells, batteries, supercapacitors, thermoelectric devices.
- **Materials:** nanocoatings, composites, catalysts, quantum dots.

Key points:
- Consumer products (smartphones, cars) contain many MEMS and nanoscale devices.
- Medical and environmental applications demand biocompatibility and reliability.

## Economic and manufacturing considerations

Key points:
- Cleanroom and capital equipment are extremely expensive; economies of scale favour large wafers and high yield.
- Design-for-manufacture, process control and yield analysis (defect density, die yield models such as Poisson yield \(Y = e^{-AD}\)) are central.
- Time to market and mask costs matter for small-volume products.
- Foundry models let designers access fabrication without owning a fab.

Tiny example: defect density \(D = 0.5/\text{cm}^2\) and die area \(A = 1\text{ cm}^2\) → \(Y = e^{-0.5} \approx 61\%\).

## Safety, environment and standards

Key points:
- Nanomaterials can pose inhalation and toxicity risks; use containment, PPE and risk assessment.
- Chemicals used (solvents, acids, dopant gases) are hazardous; fume hoods and waste treatment are required.
- Standards bodies: ISO (nanotechnology technical committees), IEC, NIST guidance.
- Sustainability: energy and water use of fabs, and end-of-life of nanomaterials.

**Exam tip:** Mention both potential benefits and hazards – regulators and examiners expect a balanced view.

## Quick self-check
1. Which technique gives atomic-resolution topography without requiring conductivity? — AFM (STM needs a conductive sample).
2. Why is MEMS packaging difficult? — Moving parts must be protected while interfacing with the environment.
3. Compute the Poisson die yield for \(A = 2\text{ cm}^2\), \(D = 0.25/\text{cm}^2\). — \(Y = e^{-0.5} \approx 61\%\).
