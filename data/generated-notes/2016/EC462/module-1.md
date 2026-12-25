# Mixed Signal Circuit Design (EC462) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the small-signal foundation for analog CMOS design and applies it to the common-source amplifier with different loads, the source-degenerated, common-gate and common-drain stages, and the cascode and folded-cascode configurations.

## MOS small-signal model
At low frequency the MOSFET behaves as a voltage-controlled current source with a finite output resistance:
- g_m = ∂I_D/∂V_GS = sqrt(2μ_n C_ox (W/L) I_D) = 2I_D/(V_GS − V_T) in saturation (long channel).
- r_o = 1/(λI_D) accounts for channel-length modulation.
- g_mb = g_m·η models the body (back-gate) effect.
- Intrinsic capacitances C_gs, C_gd, C_db and C_sb limit bandwidth; f_T = g_m/(2π(C_gs + C_gd)).

In the small-signal diagram the gate draws no current, and the drain current g_m·v_gs (plus g_mb·v_bs) is shunted by r_o.

## Common-source amplifier
- **Resistive load R_D:** A_v = −g_m(R_D ∥ r_o), R_in ≈ ∞, R_out ≈ R_D ∥ r_o.
- **Active load** (current source or diode-connected PMOS): the high output resistance gives much larger gain, A_v ≈ −g_m(r_on ∥ r_op).

Key point: gain grows with load resistance, but the same load raises output resistance and lowers the bandwidth trade-off.

**Exam tip:** For small-signal problems always draw the model with DC sources set to zero, then compute R_in and R_out using the appropriate test source.

## Source degeneration, common gate and common drain
- **Common source with source degeneration (R_S):** A_v ≈ −g_m R_D/(1 + g_m R_S); gain is reduced but linearity improves and output resistance rises.
- **Common gate:** input at the source with the gate grounded; A_v ≈ +g_m R_D, R_in ≈ 1/g_m, R_out ≈ R_D; useful as a current buffer or low-input-impedance stage.
- **Common drain (source follower):** A_v = g_m R_S/(1 + g_m R_S) ≈ 1, R_in ≈ ∞, R_out ≈ 1/g_m; a voltage buffer.

## Cascode and folded cascode
- **Cascode:** a common-source stage stacked with a common-gate device. The output resistance becomes roughly g_m2·r_o2·r_o1, so gain is much higher than a single stage. The CG device also shields the input from the output, suppressing the Miller effect and improving bandwidth, at the cost of voltage headroom.
- **Cascoded amplifier with cascode load (telescopic):** both the input pair and the load are cascoded - high gain with limited output swing.
- **Folded cascode:** the input current is folded into a cascode branch through a current source; it allows a lower input common-mode level and independent biasing, at the cost of extra bias current.

## Quick self-check
1. What is the voltage gain of a resistively loaded common-source stage? - A_v = −g_m(R_D ∥ r_o).
2. Why does a cascode improve bandwidth? - The common-gate device suppresses the Miller effect at the input.
3. What is the output resistance of a common-drain stage? - Approximately 1/g_m.
