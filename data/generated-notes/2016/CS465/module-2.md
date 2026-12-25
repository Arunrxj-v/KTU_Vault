# Bioinformatics (CS465) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module surveys the public databases that store biological data, the formats used to exchange it, and the search programs that query it. It then moves to phylogenetics, which reconstructs evolutionary relationships as trees from aligned sequences.

## Biological databases and data formats
- **Sequence data formats:** FASTA (a header line starting with `>` followed by sequence lines) and the more expressive GenBank/EMBL flat-file formats. Multiple alignments use formats such as CLUSTAL and PHYLIP.
- **GenBank** (NCBI), **EMBL-Bank** (EBI) and **DDBJ** (Japan) are the three members of the International Nucleotide Sequence Database Collaboration; they exchange data daily, so an entry deposited in one appears in all three.
- **PROSITE** is a database of protein families, domains and functional motifs, with patterns and profiles for identifying them.
- **NCBI** is a portal offering databases and search tools, including BLAST and Entrez.
- **Database searching:** given a query sequence, find similar entries.
  - **FASTA** was one of the first heuristic programs: it finds short exact word matches (ktups), scores the best diagonal runs, and realigns promising candidates with a local alignment.
  - **BLAST (Basic Local Alignment Search Tool)** finds high-scoring segment pairs (HSPs) using a seed-and-extend strategy with a word size, a substitution matrix (e.g. BLOSUM62) and an E-value threshold. Its variants (blastn, blastp, blastx, tblastn, tblastx) differ in which sequence types are compared.

**Exam tip:** BLAST's E-value is the expected number of chance hits of that score in the database; smaller is more significant.

## Phylogenetics
A phylogenetic tree represents evolutionary relationships: leaves are extant taxa, internal nodes are ancestors, and branch lengths may represent time or substitutions.
- **Tree basics:** rooted vs unrooted, binary vs multifurcating, clades, OTUs, and distance vs character data.
- **Distance methods:**
  - **UPGMA** (Unweighted Pair Group Method with Arithmetic mean) repeatedly joins the closest clusters and places the root at the midpoint, assuming a constant molecular clock. It is simple but biased when evolutionary rates differ.
  - **Neighbour joining** joins pairs that minimise total tree length using the corrected distance matrix; it is fast and works without a molecular clock, though it yields an unrooted tree.
- **Character methods:**
  - **Parsimony** finds the tree requiring the fewest character changes; the Fitch algorithm scores a given tree, and branch-and-bound or heuristics search tree space.
  - **Maximum likelihood / Bayesian** methods choose the tree maximising the probability of the observed data under an evolutionary model.
- **Additive trees** faithfully represent a distance matrix (tree metric); four-point condition $d_{ij}+d_{kl} \le \max(d_{ik}+d_{jl}, d_{il}+d_{jk})$.
- **Bootstrapping** resamples alignment columns (or sites) many times, rebuilds the tree, and reports how often each clade appears; it estimates support, not correctness of the tree.

**Exam tip:** UPGMA assumes a molecular clock; neighbour joining does not. State that difference.

## Quick self-check
1. **What are the three major nucleotide databases?** GenBank, EMBL-Bank and DDBJ.
2. **What does an E-value of $10^{-20}$ mean?** About $10^{-20}$ hits of that score or better are expected by chance in the database, so the match is highly significant.
3. **What is the difference between UPGMA and neighbour joining?** UPGMA assumes equal evolutionary rates (molecular clock); NJ uses a corrected distance matrix without that assumption.
