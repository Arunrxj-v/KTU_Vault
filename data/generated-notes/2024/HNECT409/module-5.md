# Linear Algebra For Communication (HNECT409) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module assembles the linear-algebra toolkit into complete communication blocks: frequency-domain processing, equalisation, multiple antennas and coding.

## Fourier Representation and OFDM
The DFT diagonalises circular convolution, turning filtering into pointwise multiplication.
- For a circulant channel matrix the eigenvectors are Fourier columns and the eigenvalues are the channel frequency response.
- OFDM inserts a cyclic prefix longer than the channel delay spread, making the effective channel circulant per subcarrier.
- Equalisation per subcarrier becomes a scalar division by H_k.
- Power spectral density and bandwidth follow from the frequency-domain description of the signal.
**Exam tip:** Explain why the cyclic prefix converts linear into circular convolution; it is a classic question.

## Equalisation
A dispersive channel y = h * x + n requires inversion or estimation.
- The zero-forcing equaliser inverts H(f), amplifying noise where the channel is weak.
- The MMSE equaliser balances inversion against noise enhancement.
- In matrix form, equalisation is estimation of x from y = H x + n, reusing the least-squares machinery.
- Decision feedback and adaptive filters extend the basic linear equaliser.
**Exam tip:** Compare zero forcing and MMSE on both noise amplification and residual interference.

## Coding Theory as Linear Algebra over GF(2)
Error-correcting codes are vector spaces over the binary field.
- A linear code C is the null space of a parity-check matrix H: c is a codeword iff H c^T = 0.
- Hamming distance is the minimum number of differing bits; minimum distance d corrects floor((d-1)/2) errors.
- Encoding is multiplication by a generator matrix G with H G^T = 0.
- The Hamming(7,4) code has d = 3 and corrects one error per word.
**Exam tip:** Verify H G^T = 0 before claiming two matrices form a valid code pair.

## MIMO Capacity and Beamforming
Multiple antennas exploit the spatial dimensions of the channel.
- For y = H x + n with equal-power input, capacity is log2 det(I + (P / (n_t sigma^2)) H H^H).
- At high SNR, capacity grows as min(n_t, n_r) log2(SNR), showing the multiplexing gain.
- Beamforming aligns transmission to the dominant singular vector for SNR gain; spatial multiplexing uses several singular modes.
- Diversity and multiplexing trade off depending on the precoder design.
**Exam tip:** Distinguish array gain, diversity gain and multiplexing gain; each uses the structure of H differently.

## Quick self-check
1. **Why does OFDM use a cyclic prefix?** To turn linear convolution into circular convolution per subcarrier.
2. **What is the multiplexing gain at high SNR?** min(n_t, n_r), the number of usable spatial modes.
3. **What condition defines a linear code?** Its codewords lie in the null space of the parity-check matrix H.
