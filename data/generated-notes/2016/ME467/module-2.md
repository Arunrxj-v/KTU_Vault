# Cryogenic Engineering (ME467) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Liquefaction converts a gas at ambient temperature into a cryogenic liquid. This module defines system performance parameters, explains the two cooling effects used - Joule-Thomson (isenthalpic) expansion and adiabatic expansion with work - and describes the classical liquefaction cycles and their critical components.

## System performance parameters
- **Liquid yield (y):** fraction of the compressed gas that becomes liquid, from an energy balance on the cold end.
- **Work of liquefaction (W):** compression work per unit mass of liquid produced.
- **Figure of merit (FOM):** FOM = W_min/W_actual, where the minimum work (ideal reversible process between ambient state 1 and liquid state 2) is W_min = T₀(s₁ − s₂) − (h₁ − h₂) = (h₁ − h₂) − T₀(s₁ − s₂).
- **Specific power consumption:** kWh per kg or litre of liquid.

A real cycle's FOM is typically 0.2-0.5, so there is room for improvement through better heat exchangers and expanders.

## Joule-Thomson expansion
Throttling (isenthalpic, h = constant) through a valve gives the Joule-Thomson coefficient μ_JT = (∂T/∂p)_h. For an ideal gas μ = 0; for a real gas it is positive below the inversion temperature (cooling on expansion) and negative above it. Hydrogen (inversion ≈ 200 K) and helium (≈ 40 K) must be pre-cooled before throttling can liquefy them. This is why helium liquefiers need precooling stages.

## Adiabatic expansion
Expanding gas in a turbine or reciprocating engine while doing work gives much larger temperature drops than throttling, and removes energy from the gas. Expanders are efficient but complex; they are the heart of Claude-cycle liquefiers.

## Liquefaction of gases other than neon, hydrogen and helium
- **Simple Linde-Hampson:** compressor → aftercooler → counterflow heat exchanger → JT valve → phase separator. Simple and reliable, but a low FOM because all cooling is by throttling.
- **Claude:** a fraction of the high-pressure gas is expanded in an expander at an intermediate temperature, then the rest is throttled; higher yield and FOM.
- **Cascade system:** several refrigerant circuits in series, each with a lower-boiling refrigerant (e.g., propane, ethylene, methane), as used for LNG.
- **Auto-cascade:** a mixed refrigerant is partially condensed and separated, avoiding external cascade stages - compact and efficient for small plants.

## Liquefaction of neon, hydrogen and helium
Because their inversion temperatures are below ambient, they need pre-cooling:
- **LN2-precooled Linde-Hampson and Claude systems:** liquid nitrogen cools the feed before JT expansion or expander stages.
- **Ortho-para conversion (hydrogen):** normal hydrogen is 75% ortho/25% para at ambient; at 20 K the equilibrium is almost all para. The conversion releases heat, so catalysed conversion is arranged in the heat exchanger to avoid boil-off losses.
- **Simon helium liquefier:** an early batch liquefier using throttling after precooling.
- **Collins helium liquefier:** a practical laboratory plant using multiple expander stages plus a JT stage, with storage Dewar.

## Critical components and heat exchangers
The main components are compressor, aftercooler, heat exchangers, expander, JT valve, phase separator and storage vessel. Heat exchanger types: coil tube, plate-fin (compact, high effectiveness) and regenerators (periodic flow, used in cryocoolers). The heat exchanger effectiveness directly sets the liquid yield and thus the FOM: a drop in effectiveness raises the cooling load that the liquid must absorb, reducing yield. Good insulation and low pressure drop are equally important.

**Exam tip:** sketch the block diagram of the Linde-Hampson cycle and label compressor, heat exchanger, JT valve and separator - then state why hydrogen and helium cannot be liquefied by simple Linde-Hampson.

## Quick self-check
1. Write the expression for minimum liquefaction work. - W_min = (h₁ − h₂) − T₀(s₁ − s₂).
2. Why is helium precooled before throttling? - Its inversion temperature is below ambient, so throttling at ambient would heat it.
3. What does a figure of merit of 0.3 mean? - The plant uses about 3.3 times the ideal minimum work.
