# Bioinformatics (CST468) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module gives a molecular-biology primer - genes, DNA, RNA, proteins, genomics, sequencing and the scope of bioinformatics - and then introduces sequence alignment: global and local alignment by dynamic programming, edit distance, similarity, Needleman-Wunsch and Smith-Waterman.

## Molecular biology primer
- **Genes:** stretches of DNA that encode functional products (proteins or RNAs); the unit of heredity.
- **DNA:** double helix of nucleotides (A, T, G, C) held by complementary base pairing (A-T, G-C); stores information.
- **RNA:** single-stranded; mRNA carries the message, tRNA brings amino acids, rRNA forms ribosomes.
- **Proteins:** chains of amino acids folded into structures; the workhorses of the cell.
- **Central dogma:** DNA → RNA → protein (transcription, then translation). Bioinformatics also studies reverse flows (as in retroviruses) and regulation networks.
- **Genomics:** the study of whole genomes - sequencing, assembly, annotation and comparison.
- **Sequencing techniques:** Sanger sequencing (chain termination, reads of hundreds of bases), next-generation sequencing (NGS - massively parallel short reads, high throughput), and long-read technologies.
- **Bioinformatics overview and scope:** storing, retrieving, aligning and analysing biological data; applications include genomics, proteomics, drug discovery, clinical diagnostics, agriculture and evolutionary biology.

## Sequence alignment
- **Alignment** places two or more sequences so that homologous positions line up, inserting gaps where needed.
- **Global alignment:** aligns the entire length of both sequences (best when sequences are similar and complete).
- **Local alignment:** finds the best matching subsequence (best when sequences share only a domain or motif).
- **Edit distance:** the minimum number of insertions, deletions and substitutions to turn one string into another (unit-cost edit distance).
- **Similarity:** a score that rewards matches and penalises mismatches and gaps; often expressed through percent identity, score, or E-value.
- **Dynamic programming:** builds a matrix of optimal scores for prefixes, then traces back to recover the alignment.

## Needleman-Wunsch algorithm (global)
1. Choose a scoring scheme: match `+1`, mismatch `-1`, gap `-2` (example).
2. Initialise first row and column with cumulative gap penalties.
3. Fill the matrix using:
   `F(i,j) = max( F(i-1,j-1) + s(a_i,b_j),  F(i-1,j) - d,  F(i,j-1) - d )`
   where `s` is the substitution score and `d` the gap penalty.
4. The bottom-right cell is the optimal global score.
5. **Traceback** from that cell following the choices that produced the maximum gives the alignment.

## Smith-Waterman algorithm (local)
1. Same scoring, but initialise first row and column to zero.
2. Recurrence with a zero floor:
   `F(i,j) = max( 0, F(i-1,j-1) + s(a_i,b_j), F(i-1,j) - d, F(i,j-1) - d )`
3. The maximum value anywhere in the matrix is the best local score.
4. Trace back from that maximum cell until you reach a zero - this yields the highest-scoring local alignment.

**Exam tip:** Remember the difference: NW fills the whole matrix and reads the bottom-right cell; SW restarts at zero and reads the maximum cell. Complexity is O(mn) time and memory for both.

## Quick self-check
1. What is the difference between global and local alignment? — Global aligns entire sequences; local finds the best matching subsequence.
2. Give the NW recurrence. — F(i,j) = max(F(i−1,j−1)+s, F(i−1,j)−d, F(i,j−1)−d).
3. Complexity of dynamic-programming alignment? — O(mn) time and space.

