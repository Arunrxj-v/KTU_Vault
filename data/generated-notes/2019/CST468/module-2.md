# Bioinformatics (CST468) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers biological databases and data formats (GenBank, EMBL, DDBJ, PROSITE, NCBI) and database searching with BLAST and FASTA. It then introduces phylogenetics: tree basics, construction methods (UPGMA, neighbour joining, parsimony, additive trees) and bootstrapping.

## Biological databases and data formats
- **Primary databases:** raw submitted sequences.
  - **GenBank** (NCBI, USA), **EMBL-Bank** (EBI, Europe), **DDBJ** (Japan) - nucleotide sequences exchanged through INSDC.
  - **Protein sequences:** UniProt/Swiss-Prot, PDB for structures.
- **Secondary/derived databases:** **PROSITE** - protein families and domains, motifs and profiles; Pfam, KEGG, GO.
- **NCBI:** hosts GenBank, PubMed, PubMed Central, and search tools (Entrez) plus BLAST.
- **Data formats:**
  - **FASTA:** `>` header line followed by the sequence - the simplest universal format.
  - **GenBank flat file:** LOCUS, DEFINITION, ACCESSION, FEATURES (annotations), ORIGIN (sequence) - rich but verbose.
  - EMBL format is similar to GenBank with different field labels.
- **Genomic and sequence data formats:** also FASTQ (reads + quality), GFF/GTF (annotations), VCF (variants), PDB (structures).

## Database searching: BLAST and FASTA
- **FASTA:** a heuristic search that finds high-scoring local alignments; it seeds exact k-tuple matches, extends them, and evaluates with a scoring matrix.
- **BLAST (Basic Local Alignment Search Tool):** seeds words, extends high-scoring pairs (HSPs), and evaluates significance with an E-value.
- **BLAST variants:** `blastn` (nucleotide vs nucleotide), `blastp` (protein vs protein), `blastx` (translated nucleotide vs protein), `tblastn` (protein vs translated nucleotide), `tblastx` (translated vs translated).
- **E-value:** expected number of hits with that score or better in a database of that size; E < 0.001 (or 10^-5) is usually considered significant. Lower E-value = better match. Scores depend on the scoring matrix (BLOSUM/PAM), gap penalties and database size.

**Exam tip:** E-value is not percent identity - be ready to explain both and why a hit can be identical but non-significant in a tiny database... better, why the same identity may have different E-values in different database sizes.

## Phylogenetics
- **Tree basics:** leaves = extant taxa/sequences; internal nodes = hypothetical ancestors; branches = evolutionary change; root = common ancestor. A **cladogram** shows topology only, a **phylogram** has branch lengths proportional to change, a **chronogram** to time.
- **UPGMA (Unweighted Pair Group Method with Arithmetic mean):** iteratively merges the closest pair and sets the new distance as the average of distances to all members. Assumes an equal rate of evolution (**molecular clock**) - produces an ultrametric, rooted tree.
- **Neighbour joining (NJ):** a distance method that does not assume a constant rate; each step chooses the pair minimising the total branch length criterion (`Q` matrix), producing an unrooted tree that is then rooted with an outgroup.
- **Parsimony trees:** choose the tree requiring the fewest mutation events (minimum number of changes) - searches over topologies with Fitch/Sankoff algorithms; can suffer long-branch attraction.
- **Additive trees:** distance matrices that satisfy the four-point condition are exactly representable by a tree - the basis of NJ.
- **Bootstrapping:** resample alignment columns with replacement, rebuild the tree many times (e.g., 100-1000 replicates), and report the percentage of replicates supporting each clade as a confidence measure.

**Exam tip:** UPGMA assumes a molecular clock; NJ does not - that is the key distinction for exams.

## Quick self-check
1. Which databases form the INSDC nucleotide trio? — GenBank, EMBL-Bank, DDBJ.
2. What does an E-value of 1e-20 mean? — Very significant; expected by chance about 1e-20 hits.
3. Which tree method assumes an equal evolutionary rate? — UPGMA.

