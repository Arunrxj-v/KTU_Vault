# Bioinformatics (CST468) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces R for bioinformatics: variables and data types, control flow, string manipulation and pattern matching, arrays, lists and hashes, file handling, parsing biological data and interpretation, and the Bioconductor packages used for sequence alignment and BLAST/FASTA workflows.

## R basics: variables, data types and control flow
- **Variables:** assigned with `x <- 5` (or `x = 5`); R is vectorised, so operations apply element-wise.
- **Data types:** numeric, integer, character, logical, factor (categorical), and the containers vector, matrix, array, data frame and list.
- **Control flow:**
  - `if (cond) { ... } else { ... }`
  - `for (i in 1:n) { ... }`
  - `while (cond) { ... }`
  - `apply`/`lapply`/`sapply` for vectorised iteration.
- Example: computing GC content of a sequence:
  `gc <- function(s) { b <- strsplit(s, "")[[1]]; sum(b %in% c("G","C")) / length(b) }`

## Strings, pattern matching and data structures
- **String manipulation:** `nchar`, `toupper`, `substr`, `paste`, `strsplit`, `gsub`/`sub`, `trimws`.
- **Pattern matching:** `grep("ATG", seqs)` returns indices; `grepl` returns logicals; `regexpr`/`gregexpr` return positions; `regex` supports wildcards, character classes and anchors.
- **Arrays:** multi-dimensional numeric structures, e.g., `array(0, dim = c(3,3,2))`; subset with `[i, j, k]`.
- **Lists:** ordered collections of heterogeneous elements (`list(a = 1, b = "x")`), accessed with `[[ ]]` or `$`.
- **Hashes:** R has no native hash type, but named vectors, named lists or environments (`.e <- new.env(hash = TRUE)`) provide key-value lookup, useful for codon tables or k-mer counts.

## File handling and biological data parsing
- **File handling:** `readLines`, `read.csv`/`read.table`, `writeLines`, `file()` connections, `scan`; check `file.exists` and set `setwd`/paths carefully.
- **Parsing biological data:** read FASTA records by detecting `>` headers and concatenating sequence lines; parse GenBank fields with regular expressions; parse BLAST output line by line.
- Example FASTA parser:
  `parse_fasta <- function(f) { l <- readLines(f); h <- grep("^>", l); seqs <- split(l[-h], rep(seq_along(h), diff(c(h, length(l)+1)))); sapply(seqs, paste, collapse = "") }`
- **Interpretation of output files:** extract identity, E-value, score and alignment length from BLAST tables; filter hits by E-value; map to gene annotations.

## R packages for bioinformatics
- **Bioconductor:** the repository for high-throughput biological data analysis.
- **Biostrings:** DNA/RNA/AA string containers, `readDNAStringSet`, pattern matching, reverse complement, translation.
- **msa:** multiple sequence alignment (ClustalW, MUSCLE interfaces) and alignment inspection.
- **Other useful packages:** `ape` (phylogenetics), `seqinr` (FASTA/GenBank parsing), `rentrez` (NCBI Entrez), `ggplot2` (visualisation).
- **FASTA/BLAST workflows:** read sequences with `Biostrings`, align with `msa`, run or parse BLAST results in R, and visualise trees with `ape`.

**Exam tip:** Know one FASTA parser and one GC-content function - they are the classic lab exam questions.

## Quick self-check
1. How do you assign a value in R? — With `<-` (or `=`).
2. Difference between a list and a vector in R? — A list can hold heterogeneous elements of different types; a vector holds elements of one type.
3. Which package provides DNA string handling in Bioconductor? — Biostrings.

