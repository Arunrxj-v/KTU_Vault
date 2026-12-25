# Optical Communication (EC405) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys multiplexing strategies, the passive components that implement them, SONET/SDH optical networks, free-space optical and visible-light communication, and other fiber applications such as sensors and entertainment.

## Multiplexing Strategies
- **OTDM (optical time division multiplexing):** several channels are interleaved in the time domain using short pulses and a high-speed optical clock; the demultiplexer selects individual channels.
- **SCM (subcarrier multiplexing):** multiple radio-frequency signals modulate a single optical carrier; used in cable TV and radio-over-fiber.
- **OFDM:** many closely spaced orthogonal subcarriers, robust against dispersion; optical OFDM can be implemented by FFT in the digital domain.
- **WDM (wavelength division multiplexing):** several wavelengths share one fiber; dense WDM (DWDM) spaces channels at 50-100 GHz around 1550 nm.
- **Optical CDMA:** each user is assigned an orthogonal or pseudo-orthogonal code spread over time or wavelength; multiple users share the same bandwidth. **Exam tip:** compare these schemes by capacity, cost and complexity.

## Optical Components
- **Couplers and splitters:** fused tapered couplers divide power; splitters (1×N) distribute a signal to many ports.
- **Add/drop multiplexers (OADM):** add or remove specific wavelengths from a WDM link without optoelectronic conversion.
- **Fiber grating filters:** Bragg gratings reflect a narrow band (λB = 2nΛ), used as filters, stabilisers and dispersion compensators.
- **Tunable filters:** Fabry-Perot, acousto-optic and arrayed waveguide grating filters select channels dynamically.
Performance measures include insertion loss, crosstalk, bandwidth and tuning range.

## Optical Networks and SONET/SDH
SONET (US) and SDH (international) are synchronous optical transport standards. They define a hierarchy: STS-1 at 51.84 Mb/s, OC-3/STM-1 at 155.52 Mb/s, OC-48/STM-16 at 2.5 Gb/s, and OC-192/STM-64 at 10 Gb/s. Frames carry payload, overhead for operations and a pointer that locates the payload inside the frame. Features include ring protection (UPSR/BLSR), add/drop multiplexing and interoperability. Modern networks add WDM and optical cross-connects on top of the SONET/SDH layer.

## Free Space Optics, LiFi and VLC
- **Free-space optics (FSO):** a line-of-sight optical link through the atmosphere; high bandwidth and license-free operation, but impaired by fog, rain, scintillation and obstruction.
- **LiFi / visible light communication (VLC):** data are intensity-modulated onto LED lighting and detected with photodiodes; it combines illumination with communication, is immune to RF interference, but needs line of sight and has limited range.

## Other Applications of Optical Fibers
- **Entertainment:** audio, video and lighting distribution.
- **Sensors:** fiber Bragg gratings (strain/temperature), interferometric sensors (Mach-Zehnder, Michelson), distributed acoustic sensing, and extrinsic sensors (reflectance, fluorescence) for temperature, pressure, current and rotation (fiber-optic gyroscope).
The common principle is that a measured quantity changes intensity, phase, wavelength or polarization of guided light. **Exam tip:** mention two sensor types with their principles.

## Quick self-check
1. What is the role of an OADM? - To add or drop selected wavelengths in a WDM network.
2. State the Bragg condition for a fiber grating. - λB = 2nΛ.
3. How does LiFi transmit data? - By modulating the intensity of LED light, detected by a photodiode.
