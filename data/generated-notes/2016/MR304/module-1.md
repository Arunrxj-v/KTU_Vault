# Digital Image Processing And Machine Vision (MR304) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers how images are formed, sensed and converted to digital form, plus the geometric and colour descriptions used later. The key model is the 2-D intensity function f(x, y) = i(x, y) r(x, y), where i is illumination and r is reflectance.

## Image acquisition and digitization
A sensor converts light into an electrical signal. The continuous signal is digitized by **sampling** (discretizing x and y into pixels) and **quantization** (mapping intensity to finite grey levels, usually 0-255). Samples control spatial resolution; levels control intensity resolution.

**Past KTU question:** Give a brief description about image acquisition and digitization.

## Reflectance and image formation in the eye
**Reflectance** r(x, y) is the fraction of incident light reflected by an object: 0 for total absorption, 1 for a perfect reflector; it depends on material and wavelength. Illumination and reflectance multiply, so observed brightness is their product.

In the eye, the cornea and lens focus light on the retina, where **rods** (dim light, no colour) and **cones** (bright light, colour; red/green/blue-sensitive) convert it into nerve signals sent to the brain.

**Past KTU question:** Define the term reflectance.
**Past KTU question:** Elucidate the process of image formation in eye.

## CCD camera working principle
A charge-coupled device is an array of photosensitive MOS capacitors (photosites). Each accumulates charge proportional to light during exposure; the packets are shifted through the array (bucket brigade) to an output amplifier and digitized by an ADC. Elements: photosite array, transfer gates, serial register, output amplifier and ADC.

**Past KTU question:** Write briefly about CCD camera working principle.
**Past KTU question:** What are the elements in a charge coupled device? Explain its operation.

## CCD camera resolution - worked example
Assume a 7 mm x 7 mm active area (the printed dimension is garbled) with 1024 x 1024 elements. Pixel pitch = 7 mm / 1024 = 6.84 um. With a 35 mm lens at 0.5 m, magnification m = f/d = 35/500 = 0.07, so the object field is 7 mm / 0.07 = 100 mm wide. That is 1024 / 100 = 10.24 pixels per mm at the object, and by the Nyquist criterion (two pixels per line pair) about **5.1 line pairs per mm**.

**Past KTU question:** A CCD camera chip of dimensions 7 x 7 mm and 1024 x 1024 elements is focused on a square flat area 0.5 m away. How many line pairs per mm will it resolve with a 35-mm lens?

## Affine transformation
In homogeneous coordinates, [x' y' 1] = [x y 1] x [[a, b, 0], [c, d, 0], [e, f, 1]]. The 2x2 block performs scaling, rotation and shear; (e, f) performs translation. Affine transforms preserve straight lines and parallelism but not lengths or angles.

**Past KTU question:** Explain the affine transformation.

## Colour schemes
**Additive** schemes combine light - RGB on monitors, where R + G + B = white. **Subtractive** schemes remove wavelengths from white light with pigments - CMY in printing, where cyan = white - red. HSI (hue, saturation, intensity) describes colour as humans perceive it.

**Past KTU question:** Classify the additive and difference colour scheme with suitable example.

## Scattering and visibility - discussion
In daytime, mountain light is scattered out of the line of sight while skylight is scattered in, so contrast drops and the mountains look washed out. Near sunset the light path is longer; blue light is scattered away much more strongly (Rayleigh scattering ~ 1/λ⁴), leaving red-orange light that scatters less, so the mountains are clearer. Air behaves like a vacuum only while the path is short compared with the scattering mean free path - millimetres to metres are effectively unaffected, kilometres are not.

**Past KTU question:** If one looks across a large bay in the daytime, it is often hard to distinguish the mountains on the opposite side; near sunset, they are clearly visible. Explain what is happening and estimate the scales over which the vacuum model is acceptable.

## Quick self-check
1. **Sampling vs quantization?** Sampling discretizes coordinates; quantization discretizes intensity.
2. **Range of reflectance?** 0 to 1.
3. **What does an affine transform preserve?** Straight lines and parallelism.
