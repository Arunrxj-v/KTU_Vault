# Bioinformatics (CS465) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module gives the molecular-biology background needed for bioinformatics and then introduces sequence alignment, the most fundamental computational task in the field. It covers the dynamic-programming algorithms for global and local alignment and the scoring ideas behind them.

## Molecular biology primer
- **DNA** (deoxyribonucleic acid) is a double helix of nucleotides A, T, G, C; it stores hereditary information. **Genes** are stretches of DNA that code for products.
- **RNA** is transcribed from DNA (A, U, G, C); mRNA carries the message to the ribosome, tRNA brings amino acids, rRNA forms the ribosome.
- **Proteins** are chains of amino acids folded into 3D structures; they perform most cellular functions. The central dogma is DNA -> RNA -> protein.
- **Genomics** studies whole genomes; **sequencing techniques** (e.g. Sanger and next-generation sequencing) read DNA base by base, producing long strings of A/C/G/T.
- **Bioinformatics** applies computer science, statistics and mathematics to biological data: sequence analysis, structure prediction, databases, phylogenetics and systems biology. Its scope spans medicine, agriculture and evolutionary studies.

**Exam tip:** Keep the central dogma and the base-pairing rules (A-T, G-C; A-U in RNA) ready for one-mark questions.

## Sequence alignment
Aligning two sequences means inserting gaps so that homologous positions line up. A scoring scheme rewards matches, penalises mismatches and penalises gaps (e.g. +1 match, -1 mismatch, -2 gap).
- **Global alignment** (Needleman-Wunsch) aligns the complete sequences end to end; it is appropriate when the sequences are similar in length and homologous over their full extent.
- **Local alignment** (Smith-Waterman) finds the best-scoring sub-region, useful when sequences share only a domain or a motif.
- **Edit distance** is the minimum number of insertions, deletions and substitutions turning one string into another; with unit costs it is computed by the same DP scheme.
- **Similarity** is the score of an alignment under a substitution scheme; identity is the fraction of exactly matching aligned positions.

**Dynamic programming formulation.** Let $S(i,j)$ be the best score for prefixes of length $i$ and $j$, with gap penalty $g$:
$$S(i,j) = \max\{S(i-1,j-1)+s(a_i,b_j),\ S(i-1,j)+g,\ S(i,j-1)+g\}$$
- **Needleman-Wunsch:** initialise row 0 and column 0 with cumulative gap penalties, fill the matrix with the recurrence above, and trace back from the bottom-right cell.
- **Smith-Waterman:** set negative cells to zero, use the same recurrence but floor at 0, and trace back from the maximum cell; this yields the best local segment.

**Complexity:** time and space $O(mn)$; space can be reduced to $O(\min(m,n))$ if the alignment itself is not needed.

**Exam tip:** Be able to fill a small 4x4 matrix and trace back; also state why local alignment is preferred for protein domains.

## Quick self-check
1. **What is the difference between global and local alignment?** Global aligns entire sequences; local finds the best-scoring sub-region.
2. **What does a gap penalty model?** An insertion or deletion event; affine gaps distinguish opening from extension.
3. **What is the complexity of Needleman-Wunsch?** Time and space $O(mn)$ for sequences of lengths $m$ and $n$.
