# Microwaves & Antennas (ECT401) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers antenna arrays and pattern multiplication, broadband antennas (log-periodic and helical), microstrip patch design, horn and parabolic dish antennas, and the inverted-F mobile phone antenna.

## Antenna Arrays
An array combines several elements to obtain higher gain and controllable directivity.
- **Two isotropic point sources:** the total field is the element field times the array factor (principle of pattern multiplication).
- **Array factor:** AF = Σ In·e^(j(n−1)(kd cosθ + β)) for a linear array.
- **Uniform n-element linear array:** AF = sin(nψ/2)/(n·sin(ψ/2)) with ψ = kd cosθ + β.
- **Grating lobes:** unwanted main-lobe replicas when d ≥ λ (spacing too large).
- **Broadside array:** elements in phase (β = 0), main beam perpendicular to the axis.
- **End-fire array:** β = −kd, main beam along the array axis (ordinary end-fire).
- **Phased array:** electronic phase control steers the beam without moving the antenna.
- **Adaptive array:** weights adapt to maximise signal-to-interference-plus-noise ratio (e.g. LMS, MVDR).
**Exam tip:** derive the array factor for a two-element and uniform n-element array.

## Log-Periodic Antenna Array
A log-periodic antenna has dimensions that scale by a factor τ along the axis, so its impedance and pattern are nearly frequency-independent. Design parameters are τ (scale factor), σ (spacing factor) and the boom angle α; the active region moves along the structure as frequency changes. Elements alternate in phase feed. It is a broadband (often 10:1) antenna for TV, EMC measurement and HF communication.

## Helical Antenna
A helix of diameter D, turn spacing S and N turns can operate in several modes:
- **Normal mode:** small helix, radiation broadside to the axis, like a dipole/loop combination.
- **Axial mode:** circumference about one wavelength, circular polarisation along the axis with high gain.
Design equations: C = πD ≈ λ, pitch angle α = tan⁻¹(S/(πD)), and gain grows with N. Used for satellite and space communication.

## Microstrip Rectangular Patch Antenna
A patch of length L and width W on a grounded substrate (height h, εr).
- Resonant length: L ≈ c/(2f·sqrt(εreff)) − 2ΔL, with εreff = (εr+1)/2 + (εr−1)/2·(1 + 12h/W)^(−1/2).
- Width: W = c/(2f)·sqrt(2/(εr+1)).
- **Feeding methods:** microstrip line, coaxial probe, aperture coupling, proximity coupling.
Advantages: low profile, cheap, easy to integrate; drawbacks: narrow bandwidth and low power.

## Horn, Parabolic Dish and Mobile Antennas
- **Horn antenna:** a flared waveguide; E-plane and H-plane sectors, pyramidal and conical types. Aperture field determines gain; G ≈ 10·log10(4.5·A/λ²) for a pyramidal horn (expressions given without derivation).
- **Parabolic dish:** a reflector focuses plane waves to a feed at the focus. **Cassegrain feed** uses a hyperbolic subreflector to place the feed behind the dish. Gain G = η·(4π/λ²)·A; directivity rises with dish diameter.
- **Mobile phone antenna - inverted-F antenna (IFA):** a compact, grounded quarter-wave-like structure with a shorting stub and a feed tap; low profile, multiband, used in handsets.

## Quick self-check
1. When do grating lobes appear? - When element spacing d ≥ λ.
2. What is the condition for a broadside array? - All elements excited in phase (β = 0).
3. What feeding methods are used for patch antennas? - Microstrip line, coaxial probe, aperture and proximity coupling.
